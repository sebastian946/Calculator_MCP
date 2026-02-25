#librearies
import numpy as np
from fastmcp import FastMCP

mcp = FastMCP(name="Calculator")

@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiplies two numbers.
    
    args: a (float): The first number.
          b (float): The second number.

    return: float: The product of the two numbers

    """
    return a * b

@mcp.tool(name = "add",description= "Add two numbers", tags = {"math", "addition"})
def add(a: float, b: float) -> float:
    """Adds two numbers.
    
    args: a (float): The first number.
          b (float): The second number.

    return: float: The sum of the two numbers

    """
    return a + b


@mcp.tool(name = "subtract",description= "Subtract two numbers", tags = {"math", "subtraction"})
def subtract(a: float, b: float) -> float:
    """Subtracts two numbers.
    
    args: a (float): The first number.
          b (float): The second number.

    return: float: The difference of the two numbers

    """
    return a - b

@mcp.tool(name = "divide",description= "Divide two numbers", tags = {"math", "division"})
def divide(a: float, b: float) -> float:
    """Divides two numbers.
    
    args: a (float): The first number.
          b (float): The second number.

    return: float: The quotient of the two numbers

    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

if __name__ == "__main__":
      mcp.run() #STUDIO default