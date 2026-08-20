"""SwaggerLint: Lints OpenAPI documents for broken references, missing responses and naming inconsistencies."""

__version__ = "1.0.0"

from .core import run
from .cli import main

__all__ = ["main", "run", "__version__"]