# Beauty Services Package
# This file makes the directory a Python package

__version__ = "1.0.0"

# Import main classes for easy access
try:
    from .facepp_analyzer import FacePPAnalyzer
except ImportError:
    print("⚠️ FacePPAnalyzer not available")
    FacePPAnalyzer = None

try:
    from .beauty_mongodb_manager import BeautyMongoDB
except ImportError:
    print("⚠️ BeautyMongoDB not available")
    BeautyMongoDB = None

__all__ = ["FacePPAnalyzer", "BeautyMongoDB"]
