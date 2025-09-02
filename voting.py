"""
Voting System

Task:
- Implement a simple voting system.
- Store candidates in a dictionary { "candidate_name": vote_count }
- Allow voters (by ID) to vote only once.
- Use *args to register multiple candidates at once.
- Use **kwargs to update candidate details like party, region.


// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Candidate as a class.
- Voter as a class with has_voted flag.
- Election as a manager class.
"""

# Voting System

candidates = {}  # { "candidate_name": {"votes": int, "party": str, "region": str} }
voters = set()   # To ensure one vote per voter


def register_candidates(*args, **kwargs):
    """Register multiple candidates with optional metadata."""
    for candidate in args:
        if candidate not in candidates:
            # Initialize with votes = 0 and add any metadata from kwargs
            candidates[candidate] = {"votes": 0}
            candidates[candidate].update(kwargs)
    return f"Candidates registered: {', '.join(args)}"


def cast_vote(voter_id, candidate):
    """Cast a vote if voter has not voted before."""
    if voter_id in voters:
        return "You have already voted!"
    if candidate not in candidates:
        return f"Candidate {candidate} not found!"
    
    # Record the vote
    candidates[candidate]["votes"] += 1
    voters.add(voter_id)
    return f"Vote casted for {candidate}."


def election_result():
    """Return the winner(s) and full results."""
    if not candidates:
        return "No candidates registered."

    max_votes = max(c["votes"] for c in candidates.values())
    winners = [name for name, details in candidates.items() if details["votes"] == max_votes]

    return {
        "winners": winners,
        "candidates": candidates
    }



print(register_candidates("Hon. Goddiya", "Hon. Bethel", party="Bankat Democratic Party", region="Gavin Axis"))
print(cast_vote("V001", "Hon. Goddiya"))
print(cast_vote("V002", "Hon. Bethel"))
print(cast_vote("V001", "Bob")) 
print(election_result())

