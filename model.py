import csv


class Candidate:
    """Represents a single candidate and their vote count."""

    def __init__(self, name: str, votes: int = 0) -> None:
        """
        Initialize a candidate.

        :param name: Name of the candidate.
        :param votes: Initial number of votes for the candidate.
        """
        self.name = name
        self.votes = votes


class VotingModel:
    """
    Handles all voting logic and persistence for the voting system.

    This class keeps track of:
    - Total votes for each candidate.
    - How many votes each voter ID has used.
    - Saving and loading this data from CSV files.
    """

    MAX_VOTES_PER_VOTER = 5

    def __init__(self, votes_path: str = "votes.csv", voters_path: str = "voters.csv") -> None:
        """
        Initialize the voting model and load any existing data.

        :param votes_path: File path where candidate vote totals are stored.
        :param voters_path: File path where per-voter usage is stored.
        """
        self._votes_path = votes_path
        self._voters_path = voters_path

        # Dictionary of candidate name -> Candidate object
        self._candidates = {
            "John": Candidate("John"),
            "Jane": Candidate("Jane"),
            "Alex": Candidate("Alex"),
            "Maria": Candidate("Maria"),
        }



        # Dictionary of voter_id -> number of votes used
        self._voter_counts: dict[str, int] = {}
        self.load()




    def vote_for(self, name: str, voter_id: str) -> int:
        """
        Cast a vote for a candidate from a specific voter.

        :param name: Name of the candidate to vote for.
        :param voter_id: Name of the voter (used to limit votes per person).
        :return: Number of votes remaining for this voter after this vote.
        :raises ValueError: If voter ID is empty, candidate is unknown,
                            or voter has already used all allowed votes.
        """



        voter_id = voter_id.strip()
        if not voter_id:
            raise ValueError("Voter ID cannot be empty.")
        if name not in self._candidates:
            raise ValueError("Unknown candidate: " + name)
        used = self._voter_counts.get(voter_id, 0)
        if used >= self.MAX_VOTES_PER_VOTER:
            raise ValueError(
                "This voter has already used all "
                + str(self.MAX_VOTES_PER_VOTER)
                + " allowed votes."
            )



        used = used + 1
        self._voter_counts[voter_id] = used
        self._candidates[name].votes += 1
        self.save()
        remaining = self.MAX_VOTES_PER_VOTER - used
        return remaining




    def get_votes(self, name: str) -> int:
        """
        Get the current number of votes for a candidate.

        :param name: Name of the candidate.
        :return: Number of votes for the candidate.
        :raises ValueError: If the candidate name is unknown.
        """
        if name not in self._candidates:
            raise ValueError("Unknown candidate: " + name)
        return self._candidates[name].votes





    def total_votes(self) -> int:
        """
        Calculate the total number of votes cast for all candidates.

        :return: Sum of votes for all candidates.
        """
        total = 0
        for candidate in self._candidates.values():
            total += candidate.votes
        return total



    def reset(self) -> None:
        """
        Reset all candidate vote counts and voter limits, then save to disk.
        """
        for candidate in self._candidates.values():
            candidate.votes = 0

        self._voter_counts = {}
        self.save()





    def save(self) -> None:
        """
        Save candidate vote totals and voter usage information to CSV files.

        :raises RuntimeError: If saving either file fails.
        """
        # Save candidate totals
        try:
            with open(self._votes_path, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["name", "votes"])
                for candidate in self._candidates.values():
                    writer.writerow([candidate.name, candidate.votes])
        except Exception as exc:
            raise RuntimeError("Failed to save candidate votes: " + str(exc))

        # Save voter counts
        try:
            with open(self._voters_path, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["voter_id", "votes_used"])
                for voter_id, count in self._voter_counts.items():
                    writer.writerow([voter_id, count])
        except Exception as exc:
            raise RuntimeError("Failed to save voter information: " + str(exc))

    def load(self) -> None:
        """
        Load candidate vote totals and voter usage from CSV files, if they exist.

        If the files do not exist (for example, on the first run),
        this method silently skips loading.
        """
        # Load candidate totals
        try:
            with open(self._votes_path, "r", newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    name = (row.get("name") or "").strip()
                    votes_str = (row.get("votes") or "").strip()
                    if name in self._candidates:
                        try:
                            self._candidates[name].votes = int(votes_str)
                        except ValueError:
                            # Ignore malformed rows
                            pass
        except FileNotFoundError:
            # No file yet is fine on first run
            pass
        except Exception as exc:
            raise RuntimeError("Failed to load candidate votes: " + str(exc))

        # Load voter counts
        try:
            with open(self._voters_path, "r", newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    voter_id = (row.get("voter_id") or "").strip()
                    used_str = (row.get("votes_used") or "").strip()
                    if voter_id:
                        try:
                            self._voter_counts[voter_id] = int(used_str)
                        except ValueError:
                            # Ignore malformed rows
                            pass
        except FileNotFoundError:
            pass
        except Exception as exc:
            raise RuntimeError("Failed to load voter information: " + str(exc))
