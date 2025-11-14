import ollama
import re

model_name = "qwen2.5:0.5b"  
prompt = "Write a Python function 'factorial' to generate the factorial of the number"

generated_code = ollama.generate(model=model_name, prompt=prompt)
raw_code = generated_code['response']

filename = "prime_num_2.py"

match_tag = re.search(r"\[PYTHON\]\s*(.*?)\s*\[/PYTHON\]", raw_code, re.DOTALL | re.IGNORECASE)
match_md = re.search(r"```(?:python)?(.*?)```", raw_code, re.DOTALL | re.IGNORECASE)

if match_tag:
    clean_code = match_tag.group(1).strip()
elif match_md:
    clean_code = match_md.group(1).strip()

with open(filename, "w") as f:
    f.write(clean_code)

print(f"Created the file {filename}.")

import importlib.util
import unittest

spec = importlib.util.spec_from_file_location("prime_num", filename)
ai_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ai_module)


class TestAI(unittest.TestCase):

    def test_example(self):
        if hasattr(ai_module, "is_prime"):
            t = ai_module.is_prime
            result = t(10)
            self.assertTrue(result == 'No', 'Actually not a prime number.')

            result = t(19)
            self.assertTrue(result == 'Yes', '19 is prime number.')


suite = unittest.TestLoader().loadTestsFromTestCase(TestAI)
result = unittest.TextTestRunner(verbosity=2).run(suite)
print(result)
