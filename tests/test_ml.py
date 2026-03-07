import pytest
import os
from app.ml.service import ml_service

def test_ml_service_loaded():
    """Ensure ML models are loaded (requires models to be trained first)."""
    assert ml_service.model is not None, "Classification model should be loaded."
    assert ml_service.time_model is not None, "Regression model should be loaded."

def test_categorization():
    """Test if common keywords trigger correct categorization."""
    test_cases = [
        ("Buy milk and eggs", "Shopping"),
        ("Finish the project report", "Work"),
        ("CRITICAL: Fix production server", "Urgent"),
        ("Call Mom", "Personal")
    ]
    
    for title, expected in test_cases:
        prediction = ml_service.predict_category(title)
        assert prediction == expected, f"Expected {expected} for '{title}', but got {prediction}"

def test_time_estimation():
    """Test if time estimation returns a valid integer (> 0)."""
    title = "Write unit tests for API"
    estimated_time = ml_service.predict_time(title)
    
    assert isinstance(estimated_time, int), "Estimated time should be an integer."
    assert estimated_time > 0, "Estimated time should be greater than 0."

def test_uncategorized_handling():
    """Test behavior with unexpected input (model should still return a category or default)."""
    title = "asdfghjkl"
    prediction = ml_service.predict_category(title)
    assert isinstance(prediction, str), "Should return a string category even for junk input."
