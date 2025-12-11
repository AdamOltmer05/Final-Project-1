from PyQt6.QtWidgets import *
from ui_vote_window import *





class VoteWindow(QMainWindow, Ui_MainWindow):
    """
    Main GUI window for the voting system.

    Handles:
    - Voter ID validation
    - Casting votes
    - Showing current results
    - Resetting votes
    """




    def __init__(self, model, parent=None):
        """
        Initialize the voting window and connect UI components.

        :param model: The VotingModel instance that handles data logic.
        :param parent: Optional parent widget.
        """
        super().__init__(parent)
        self.setupUi(self)
        self._model = model



        # Label is used to show messages instead of popups.
        self.lblResults.setText("")
        self.lblResults.setWordWrap(True)
        # Connect candidate voting buttons
        self.btnVoteJohn.clicked.connect(self.vote_john)
        self.btnVoteJane.clicked.connect(self.vote_jane)
        self.btnVoteAlex.clicked.connect(self.vote_alex)
        self.btnVoteMaria.clicked.connect(self.vote_maria)
        # Connect other buttons
        self.btnShowResults.clicked.connect(self.show_results)
        self.btnReset.clicked.connect(self.reset_votes)

    #INDIVIDUAL CANDIDATE BUTTON SLOTS



    def vote_john(self) -> None:
        """Process a vote for John."""
        self.handle_vote("John")



    def vote_jane(self) -> None:
        """Process a vote for Jane."""
        self.handle_vote("Jane")



    def vote_alex(self) -> None:
        """Process a vote for Alex."""
        self.handle_vote("Alex")



    def vote_maria(self) -> None:
        """Process a vote for Maria."""
        self.handle_vote("Maria")

    #MAIN SHARED VOTE HANDLER




    def handle_vote(self, candidate_name: str) -> None:
        """
        Validate voter ID, cast a vote, and show remaining votes.

        :param candidate_name: The name of the candidate receiving the vote.
        """
        voter_id = self.lineVoterId.text().strip()
        # Validate voter name is not empty
        if not voter_id:
            self.lblResults.setText("Voter ID cannot be empty.")
            return

        # Validate voter name contains only letters and spaces
        if not all(ch.isalpha() or ch.isspace() for ch in voter_id):
            self.lblResults.setText("Invalid Voter ID - Please enter your name.")
            return

        # Try casting the vote
        try:
            remaining_votes = self._model.vote_for(candidate_name, voter_id)

        except ValueError as error:
            self.lblResults.setText(str(error))
            return
        except Exception as error:
            self.lblResults.setText("Unexpected error: " + str(error))
            return
        # Success message
        self.lblResults.setText(
            "You voted for " + candidate_name + "\n"
            + str(remaining_votes) + " votes remaining"
        )

    #Show Results
    def show_results(self) -> None:
        """Display the current vote totals for all candidates."""
        john_votes = self._model.get_votes("John")
        jane_votes = self._model.get_votes("Jane")
        alex_votes = self._model.get_votes("Alex")
        maria_votes = self._model.get_votes("Maria")
        total_votes = self._model.total_votes()
        QMessageBox.information(
            self,
            "Current Results",
            "John:  " + str(john_votes) + "\n"
            "Jane:  " + str(jane_votes) + "\n"
            "Alex:  " + str(alex_votes) + "\n"
            "Maria: " + str(maria_votes) + "\n\n"
            "Total votes: " + str(total_votes)
        )

    #Reset all Votess
    def reset_votes(self) -> None:
        """Reset all candidate votes and voter usage counts."""
        confirm_reset = QMessageBox.question(
            self,
            "Reset All Votes",
            "Are you sure you want to reset ALL votes and voter limits?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if confirm_reset != QMessageBox.StandardButton.Yes:
            return
        try:
            self._model.reset()
        except Exception as error:
            self.lblResults.setText("Error while resetting: " + str(error))
            return
        self.lblResults.setText("All votes and voter limits have been reset.")
