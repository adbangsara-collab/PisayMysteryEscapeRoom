from abc import ABC, abstractmethod

class EscapePuzzle(ABC):

  def __init__(self, puzzle_name, answer):
    self.puzzle_name = puzzle_name
    self.answer = answer
    answer = ""

  def __init__(self):
    self.solved = False
    self.attempts = 0


  def get_status():
    pass

  def get_attempts():
    pass

  def is_correct(user_answer):
    pass

  def mark_solved():
    pass

  def record_attempt():
    pass

  def is_locked_out():
    pass


#• get_status() – Return the puzzle's completion status.
#• get_attempts() – Return the number of incorrect attempts.
#• is_correct(user_answer) – Compare the submitted answer with the private correct answer.
#• mark_solved() – Change the completion status to True.
#• record_attempt() – Increase the incorrect attempt counter by one, without exceeding three.
#• is_locked_out() – Return True when the puzzle is unsolved and has reached three incorrect attempts.

#=====================================================================

    

    
  