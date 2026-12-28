# test_starterpackcodeai.py
"""
Tests for StarterPackCodeAI module.
"""

import unittest
from starterpackcodeai import StarterPackCodeAI

class TestStarterPackCodeAI(unittest.TestCase):
    """Test cases for StarterPackCodeAI class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = StarterPackCodeAI()
        self.assertIsInstance(instance, StarterPackCodeAI)
        
    def test_run_method(self):
        """Test the run method."""
        instance = StarterPackCodeAI()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
