import ast
import re

source = '''
def greet(name):
    msg = "def fake(): not a function"
    return f"Hello {name}"

# def commented_out(): pass

async def fetch(url, *, timeout=5):
    ...
'''

print(re.findall(r"def (\w+)\(", source))          # finds text in strings and comments too
tree = ast.parse(source)
print([n.name for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))])
