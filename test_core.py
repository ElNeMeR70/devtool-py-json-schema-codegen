import unittest
from core import infer_types

class TestCodegen(unittest.TestCase):
    def test_infer_types(self):
        out = infer_types({"user_id": 42, "email": "dev@test.io", "verified": True}, "UserDto")
        self.assertIn("class Userdto(BaseModel):", out["pydantic"])
        self.assertIn("user_id: number;", out["typescript"])
        self.assertIn("z.boolean()", out["zod"])
        self.assertIn('`json:"user_id"`', out["go"])

if __name__ == "__main__":
    unittest.main()
