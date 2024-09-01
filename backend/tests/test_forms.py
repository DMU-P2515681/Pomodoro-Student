from backend.forms import RegistrationForm
from unittest.mock import patch, Mock

def test_successful_registration():
    with patch('backend.models.User.query.filter_by') as mock_query:
        mock_query.return_value.first.return_value = None 
        
        form = RegistrationForm(username="six", email="six@gmail.com", password="sixsix")
        assert form.validate() is True
        assert form.errors == {}