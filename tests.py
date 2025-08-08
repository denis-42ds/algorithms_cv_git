#!/usr/bin/env python3
import random
import string
import unittest
from tasks.alphabet_position import alphabet_position
from tasks.archivator import archiving
from tasks.bit_counting import count_bits
from tasks.lost_number import lost_number
from tasks.vowel_count import get_count

class Tests(unittest.TestCase):
  """ Тесты для решений """

  def test_alphabet_position(self):
    self.assertEqual(alphabet_position("The sunset sets at twelve o' clock."),
      "20 8 5 19 21 14 19 5 20 19 5 20 19 1 20 20 23 5 12 22 5 15 3 12 15 3 11")
    self.assertEqual(alphabet_position("The narwhal bacons at midnight."),
      "20 8 5 14 1 18 23 8 1 12 2 1 3 15 14 19 1 20 13 9 4 14 9 7 8 20")
    
  def test_alphabet_position_numbers(self):
    for i in range(15):
      self.assertEqual(alphabet_position(''.join(random.choice(string.digits) for _ in range(10))),
        "")

  def test_archiving(self):
    self.assertEqual(archiving("AAHBBBCCCDDTTTTTTTEEEEEAAAAAAAAAAA"), "2AH3B3C2D7T5E11A")
    self.assertEqual(archiving("WWWHHHTTTTTTTTP"), "3W3H8TP")
    self.assertEqual(archiving("ABCDE"), "ABCDE")
    self.assertEqual(archiving("DDD"), "3D")
    self.assertEqual(archiving("WFFGGGH"), "W2F3GH")
    self.assertEqual(archiving(""), "")

  def test_count_bits(self):
    self.assertEqual(count_bits(0), 0)
    self.assertEqual(count_bits(4), 1)
    self.assertEqual(count_bits(7), 3)
    self.assertEqual(count_bits(9), 2)
    self.assertEqual(count_bits(10), 2)
    self.assertEqual(count_bits(1024), 1)

  def test_lost_number(self):
    self.assertEqual(lost_number([1, 6, 8, 3, 9, 10, 2, 4, 7]), 5)
    self.assertEqual(lost_number([1, 6, 8, 9, 10, 2, 4, 7, 5]), 3)
    self.assertEqual(lost_number([2, 6, 8, 9, 10, 3, 4, 7, 5]), 1)
    self.assertEqual(lost_number([]), 1)
    self.assertEqual(lost_number([2, 6, 8, 9, 10, 3, 4, 7, 5, 11]), 1)
    self.assertEqual(lost_number([2, 6, 8, 9, 10, 3, 4, 7, 5, 1]), 11)
    self.assertEqual(lost_number([1,2,3,4]), 5)

  def test_vowel(self):
    self.assertEqual(get_count("abracadabra"), 5)
    self.assertEqual(get_count("abrac123123a  da11bra"), 5)
    self.assertEqual(get_count("abrAaac12332d123a  da11bra"), 7)
    self.assertEqual(get_count(""), 0)

if __name__ == '__main__':
  unittest.main()