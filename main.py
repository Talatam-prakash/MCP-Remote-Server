from fastmcp import FastMCP
import os

mcp = FastMCP("mcp-remote-server")

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers
    Args:
        a: The first number
        b: The second number
    Returns:
        The sum of the two numbers
    """
    return a + b

@mcp.tool
def subtract(a: int, b: int) -> int:
    """Subtract two numbers
    Args:
        a: The first number
        b: The second number
    Returns:
        The difference of the two numbers
    """
    return a - b

@mcp.tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers
    Args:
        a: The first number
        b: The second number
    Returns:
        The product of the two numbers
    """
    return a * b

@mcp.tool
def divide(a: int, b: int) -> int:
    """Divide two numbers
    Args:
        a: The first number
        b: The second number
    Returns:
        The quotient of the two numbers
    """
    return a / b

if __name__ == "__main__":
    port = os.getenv("PORT", 8000)
    mcp.run(transport="http", host="0.0.0.0", port=port)