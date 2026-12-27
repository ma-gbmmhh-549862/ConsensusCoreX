# test_consensuscorex.py
"""
Tests for ConsensusCoreX module.
"""

import unittest
from consensuscorex import ConsensusCoreX

class TestConsensusCoreX(unittest.TestCase):
    """Test cases for ConsensusCoreX class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ConsensusCoreX()
        self.assertIsInstance(instance, ConsensusCoreX)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ConsensusCoreX()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
