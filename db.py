"""
This the Firestore database connection for the Discord bot.

Uses Firebase Admin SDK with a service account JSON file.
The path to the JSON file is set in .env as FIREBASE_SERVICE_ACCOUNT_PATH

Database structure (VERY IMPORTANT TO MAINTAIN THIS):
  Challenges --> one doc per challenge
  ChallengeSubmissions --> one doc per member per challenge
  ChallengeSubmissionsCode --> one doc per code submission
"""
import firebase_admin
from firebase_admin import credentials, firestore
from google.cloud.firestore_v1 import ArrayUnion
from datetime import datetime
import os

# Path to the service account JSON file (set in .env) 
_cred_path = os.getenv('FIREBASE_SERVICE_ACCOUNT_PATH', 'serviceAccountKey.json')

# Initialize Firebase Admin SDK (only once)
_cred = credentials.Certificate(_cred_path)
firebase_admin.initialize_app(_cred)

# Firestore client (private, used by the functions below)
_db = firestore.client()


# Read Functions

def ping():
    # Ping firestore. Returns true or false.
    docs = _db.collection('Challenges').limit(1).stream()
    return sum(1 for _ in docs) > 0

def get_all_challenges():
    # Return a list of all challenges, newest first. Each item has challengeId and challengeName.
    docs = _db.collection('Challenges').order_by('challengeCreation', direction='DESCENDING').stream()
    return [doc.to_dict() for doc in docs]

def get_challenge(challenge_id):
    # Return a single challenge dict, or None if it doesn't exist.
    doc = _db.collection('Challenges').document(challenge_id).get()
    if doc.exists:
        return doc.to_dict()
    return None


# ── Write Functions ──

def submit_solution(challenge_id, member_name, code):
    """
    Submit code for a challenge. Returns a dict with attempt_number, submission_id, and challenge_name.
    """
    # 1. Check challenege exists
    challenge = get_challenge(challenge_id)
    if not challenge:
        raise ValueError(f"Challenge `{challenge_id}` not found.")

    # 2. Check and set what attempt this is by searching for challenege submissions by this user
    sub_doc_id = f"{challenge_id}_{member_name}"
    sub_ref = _db.collection('ChallengeSubmissions').document(sub_doc_id)
    sub_doc = sub_ref.get()

    attempt_number = 1
    if sub_doc.exists:
        history = sub_doc.to_dict().get('submissionHistory', [])
        attempt_number = len(history) + 1

    # 3. Timestamp submission and create the code document so we can eventually push it to database
    now = datetime.utcnow().isoformat() + 'Z'
    code_ref = _db.collection('ChallengeSubmissionsCode').document()
    submission_id = code_ref.id

    # 4. Batch write — both docs (challenege submission and challenege submission code)succeed or both fail
    batch = _db.batch()

    batch.set(code_ref, {
        'submissionId': submission_id,
        'submissionDate': now,
        'submissionCode': code,
    })

    # Array union makes sure we don't duplicate or overwrite entries
    batch.set(sub_ref, {
        'challengeId': challenge_id,
        'memberName': member_name,
        'lastActivityDate': now,
        'submissionHistory': ArrayUnion([{
            'attempt': attempt_number,
            'submissionDate': now,
            'submissionId': submission_id,
        }]),
    }, merge=True)

    batch.commit()

    return {
        'attempt_number': attempt_number,
        'submission_id': submission_id,
        'challenge_name': challenge.get('challengeName', challenge_id),
    }
