"""Validation tests to ensure the testing infrastructure is working correctly."""

import pytest
import os
import sys
import tempfile


class TestInfrastructureValidation:
    """Test that the testing infrastructure is set up correctly."""

    def test_pytest_working(self):
        """Test that pytest is working correctly."""
        assert True

    def test_fixtures_available(self, temp_dir, temp_file, mock_config):
        """Test that fixtures are available and working."""
        assert os.path.isdir(temp_dir)
        assert os.path.isfile(temp_file)
        assert mock_config.iocServer == "localhost"

    def test_coverage_enabled(self):
        """Test that coverage is enabled by checking if pytest-cov is available."""
        try:
            import pytest_cov
            assert True
        except ImportError:
            pytest.fail("pytest-cov is not available")

    def test_mock_available(self):
        """Test that pytest-mock is available."""
        try:
            import pytest_mock
            assert True
        except ImportError:
            pytest.fail("pytest-mock is not available")

    @pytest.mark.unit
    def test_unit_marker(self):
        """Test that unit marker is working."""
        assert True

    @pytest.mark.integration
    def test_integration_marker(self):
        """Test that integration marker is working."""
        assert True

    @pytest.mark.slow
    def test_slow_marker(self):
        """Test that slow marker is working."""
        assert True

    def test_temp_dir_fixture(self, temp_dir):
        """Test that temp_dir fixture creates a valid directory."""
        assert os.path.isdir(temp_dir)
        test_file = os.path.join(temp_dir, "test.txt")
        with open(test_file, 'w') as f:
            f.write("test")
        assert os.path.exists(test_file)

    def test_temp_file_fixture(self, temp_file):
        """Test that temp_file fixture creates a valid file."""
        assert os.path.isfile(temp_file)
        with open(temp_file, 'w') as f:
            f.write("test content")
        with open(temp_file, 'r') as f:
            assert f.read() == "test content"

    def test_sample_directories(self, sample_ioc_dir, sample_conf_dir):
        """Test that sample directory fixtures work."""
        assert os.path.isdir(sample_ioc_dir)
        assert os.path.isdir(sample_conf_dir)
        
        # Check for sample files
        ioc_files = [f for f in os.listdir(sample_ioc_dir) if f.endswith('.ioc')]
        conf_files = [f for f in os.listdir(sample_conf_dir) if f.endswith('.conf')]
        
        assert len(ioc_files) > 0
        assert len(conf_files) > 0

    def test_mock_ioc_file_fixture(self, mock_ioc_file):
        """Test that mock IOC file fixture provides valid content."""
        assert isinstance(mock_ioc_file, str)
        assert '<?xml version="1.0"' in mock_ioc_file
        assert 'test.exe' in mock_ioc_file