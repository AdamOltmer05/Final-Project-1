from model import *
from vote_window import *




def main():
    app = QApplication([])
    model = VotingModel()
    window = VoteWindow(model)
    window.show()
    app.exec()

if __name__ == "__main__":
    main()
