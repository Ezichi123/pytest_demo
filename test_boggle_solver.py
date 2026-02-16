import unittest
from boggle_solver import Boggle

class TestBoggleSolver(unittest.TestCase):
  def test_frame1_baseline(self):
    """
    -valid 4x4 board, normal dictionary, expect multiple known words.
    -diagonals allowed
    -No cube reuse needed
    -Min length >= 3
    -Includes special tiles: "St", "Qu"
    """

    grid = [
            ["T",  "W",  "Y",  "R"],
            ["E",  "N",  "P",  "H"],
            ["G",  "St", "Qu", "R"],
            ["O",  "N",  "T",  "A"],
        ]
    dictionary = [
            "art", "ego", "gent", "get", "net", "new", "newt",
            "prat", "pry", "qua", "quart", "rat", "tar", "tarp",
            "ten", "went", "wet",
            # some invalid/noise to ensure solver doesn't invent words
            "arty", "egg", "not",
        ]

    game = Boggle(grid, dictionary)
    result = set(game.getSolution())

    self.assertIn("art", result)
    self.assertIn("ego", result)
    self.assertIn("quart", result)
    self.assertIn("rat", result)
    self.assertIn("qua", result)

    self.assertNotIn("arty", result)
    self.assertNotIn("egg", result)
    self.assertNotIn("not", result)

  def test_frame2_diagonalOnly(self):
    """
    Frame 2: words exists only via diagonal adjacency
    Verifies diagonal are allowed.
    """
    grid = [
      ["C", "X", "X"],
      ["X", "A", "X"],
      ["X", "X", "T"],      
    ]
    dictionary = ["cat", "ca", "cta"]

    game = Boggle(grid, dictionary)
    result = set(game.getSolution())

    self.assertIn("cat", result)

    self.assertNotIn("ca", result)
    self.assertNotIn("cta", result)

  def test_frame3_repeatedTiles(self):
    """
    Frame 3: a word is only possible if the solver reuses a tiles
    Verifies that tiles cannot be reused
    """
    grid = [
      ["A", "B"],
      ["X", "X"],
    ]

    dictionary = ["aba"]

    game = Boggle(grid, dictionary)
    result = set(game.getSolution())

    self.assertNotIn("aba", result)

  def test_frame4_lengthCheck(self):
    """
    Frame 4: Dictionary contains words of varying lengths
    Verifies words shorter than 3 are excluded
    """

    grid = [
      ["C", "A", "T"],
      ["X", "X", "X"],
      ["X", "X", "X"],
    ]

    dictionary = ["ca", "cat", "at"]

    game = Boggle(grid, dictionary)
    result = set(game.getSolution())

    self.assertNotIn("ca", result)
    self.assertNotIn("a", result)
    self.assertIn("cat", result)

  def test_frame5_doubleLetterTiles(self):
    """
    Verifies that special two lettert tiles 'Qu', 'St', 'Ie'
    """
    grid = [
       ["Qu", "A",  "X"],
        ["St", "A",  "X"],
        ["Ie", "R",  "X"],
    ]

    dictionary = ["qua", "sta", "ier", "qa", "sa", "ir", "qat"]

    game = Boggle(grid, dictionary)
    result = set(game.getSolution())

    self.assertIn("qua", result)
    self.assertIn("sta", result)
    self.assertIn("ier", result)

    self.assertNotIn("qa", result)
    self.assertNotIn("sa", result)
    self.assertNotIn("ir", result)
    self.assertNotIn("qat", result)

  def test_frame6_rawQ(self):
    """
    Frame 6: Verifies there are no raw 'Q' tiles
    Words requiring a standalone 'q' should not be found
    """

    grid = [
      ["Qu", "A", "T"],
        ["X",  "X", "X"],
        ["X",  "X", "X"],
    ]

    dictionary = ["qua", "qat"]

    game = Boggle(grid, dictionary)
    result = set(game.getSolution())

    self.assertIn("qua", result)
    self.assertNotIn("qat", result)

  def test_frame7_emptyDictionary(self):
    """
    Frame 7: Empty dictionary => no words can be found
    """
    grid = [
        ["T", "W", "Y", "R"],
        ["E", "N", "P", "H"],
        ["G", "St", "Qu", "R"],
        ["O", "N", "T", "A"],
    ]

    dictionary = []

    game = Boggle(grid, dictionary)
    result = set(game.getSolution())

    self.assertEqual(len(result), 0)

  def test_frame8_equalGrid(self):
    """
    Frame: Input validation - grid must be NxN
    rectangular grids should return an empty list
    """

    grid = [
      ["C", "A", "T"],
      ["X", "X", "X"],
    ]

    dictionary = ["cat"]

    game = Boggle(grid, dictionary)
    result = set(game.getSolution())

    self.assertEqual(len(result), 0)

  def test_frame9_noWordsFoundWithNonEmptyDictionary(self):
    """
    Frame 9: Non-empty dictionary, but no dictionary words can be formed on the board.
    Expect and empty solution
    """

    grid = [
      ["A", "B", "C"],
      ["D", "E", "F"],
      ["G", "H", "J"],
    ]

    dictionary = ["cat", "dog", "went", "quart", "sta", "ier"]

    game = Boggle(grid, dictionary)
    result = set(game.getSolution())

    self.assertEqual(len(result), 0)

  def test_frame10_findsWordsWithMixedCaseInputs(self):
    """
    Frame: Mixed-case board and dictionary.
    Expect solver to find words regardless of case (case normalization).
    """

    grid = [
      ["c", "A", "t"],
        ["X", "X", "X"],
        ["X", "X", "X"],
    ]

    dictionary = dictionary = ["CAT", "Cat", "caT", "dog"]

    game = Boggle(grid, dictionary)
    result = set(game.getSolution())

    self.assertTrue(any(w.lower() == "cat" for w in result))
    self.assertFalse(any(w.lower() == "dog" for w in result))

    



    






    

  



if __name__ == "__main__":
  unittest.main()