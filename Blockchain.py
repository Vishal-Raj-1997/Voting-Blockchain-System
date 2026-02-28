import hashlib
import time

# ---------------------------
# Block Class
# ---------------------------
class Block:
    def __init__(self, index, voter_id,vote,previous_hash):
        self.index = index
        self.timestamp = time.time()
        self.voter_id = voter_id
        self.vote=vote
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        value=str(self.index) + str(self.timestamp) + (self.voter_id) + (self.previous_hash)
        return hashlib.sha256(value.encode()).hexdigest()


# ---------------------------
# Blockchain Class
# ---------------------------
class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]
        self.voters=set()
        self.candidates=set()

    def create_genesis_block(self):
        return Block(0,"Genesis","None","0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_candidate(self, candidate_name):
        self.candidates.add(candidate_name)
        
    '''def add_candidate(self, candidate_name):
        if candidate_name in self.candidates:
            print("Candidate already exists!")
            return False
        self.candidates.add(candidate_name)
        print(f"Candidate '{candidate_name}' added successfully!")
        return True'''

    def cast_vote(self,voter_id,candidate_name):
        if candidate_name not in self.candidates:
            print("Candidate not found!")
            return False
        if voter_id in self.voters:
            print("Voter already voted!")
            return False

        latest_block = self.get_latest_block()
        new_block=Block(len(self.chain),voter_id,candidate_name,latest_block.hash)
        self.chain.append(new_block)
        self.voters.add(voter_id)
        print(f"Vote cast successfully for {candidate_name} by {voter_id}")
        return True

    def is_chain_valid(self):
        for i in range(1,len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i-1]

            if current_block.hash!=current_block.calculate_hash():
                return False

            if current_block.previous_hash!=previous_block.hash:
                return False
            return True

    def count_votes(self):

        results = {}

        for candidate in self.candidates:
            results[candidate] = 0
        for block in self.chain[1:]:
            results[block.vote] += 1
        return results


if __name__ == "__main__":
    blockchain = Blockchain()
    blockchain.add_candidate("Candidate A")
    blockchain.add_candidate("Candidate B")

    blockchain.cast_vote("voter1", "Candidate A")
    blockchain.cast_vote("voter2", "Candidate B")

    print("\nBlockchain is valid:", blockchain.is_chain_valid())

    print("\nVote counts:")
    for candidate, count in blockchain.count_votes().items():
        print(f"{candidate}: {count}")

    print("\nBlockchain contents:")
    for block in blockchain.chain:
        print(f"Index: {block.index}")
        print(f"Timestamp: {block.timestamp}")
        print(f"Voter ID: {block.voter_id}")
        print(f"Vote: {block.vote}")
        print(f"Hash: {block.hash}")


'''if __name__ == "__main__":
    blockchain = Blockchain()

    while True:
        print("\n====== Voting Blockchain System ======")
        print("1. Add Candidate")
        print("2. Cast Vote")
        print("3. View Results")
        print("4. Print Blockchain")
        print("5. Validate Blockchain")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter candidate name: ")
            blockchain.add_candidate(name)

        elif choice == "2":
            voter = input("Enter voter ID: ")
            candidate = input("Enter candidate name: ")
            blockchain.cast_vote(voter, candidate)

        elif choice == "3":
            print("\nVote Counts:")
            results = blockchain.count_votes()
            for candidate, count in results.items():
                print(f"{candidate}: {count}")

        elif choice == "4":
            print("\nBlockchain Contents:")
            for block in blockchain.chain:
                print("\n-------------------")
                print(f"Index: {block.index}")
                print(f"Timestamp: {block.timestamp}")
                print(f"Voter ID: {block.voter_id}")
                print(f"Vote: {block.vote}")
                print(f"Hash: {block.hash}")

        elif choice == "5":
            print("\nBlockchain is valid:", blockchain.is_chain_valid())

        elif choice == "6":
            print("Exiting system...")
            break

        else:
            print("Invalid choice! Try again.")'''





