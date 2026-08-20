import unittest
from src.consumer import apply
class CdcTests(unittest.TestCase):
 def test_update_replaces_state(self): self.assertEqual(apply([{"op":"c","after":{"order_id":"1"}},{"op":"u","after":{"order_id":"1","x":2}}])["1"]["x"],2)
