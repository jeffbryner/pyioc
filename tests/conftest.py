"""Shared pytest fixtures for pyioc testing."""

import os
import tempfile
import shutil
import pytest
from unittest.mock import Mock, patch


@pytest.fixture
def temp_dir():
    """Create a temporary directory for testing."""
    temp_path = tempfile.mkdtemp()
    yield temp_path
    shutil.rmtree(temp_path, ignore_errors=True)


@pytest.fixture
def temp_file():
    """Create a temporary file for testing."""
    fd, temp_path = tempfile.mkstemp()
    os.close(fd)
    yield temp_path
    try:
        os.unlink(temp_path)
    except OSError:
        pass


@pytest.fixture
def mock_config():
    """Mock configuration object."""
    config = Mock()
    config.iocServer = "localhost"
    config.serverPort = "8080"
    config.sslEnabled = True
    config.certFile = "test.crt"
    config.keyFile = "test.key"
    return config


@pytest.fixture
def mock_ioc_file():
    """Mock IOC file content."""
    return """<?xml version="1.0" encoding="UTF-8"?>
<ioc xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" 
     xmlns="http://openioc.org/schemas/OpenIOC_1.1" 
     id="test-ioc" 
     version="1.1">
  <short_description>Test IOC</short_description>
  <description>Test IOC for unit testing</description>
  <definition>
    <Indicator operator="OR" id="test-indicator">
      <IndicatorItem id="test-item" condition="is">
        <Context document="FileItem" search="FileItem/FileName" type="mir"/>
        <Content type="string">test.exe</Content>
      </IndicatorItem>
    </Indicator>
  </definition>
</ioc>"""


@pytest.fixture
def mock_ssl_context():
    """Mock SSL context for testing."""
    with patch('M2Crypto.SSL.Context') as mock_ctx:
        yield mock_ctx


@pytest.fixture
def mock_soap_client():
    """Mock SOAP client for testing."""
    with patch('SOAPpy.SOAPProxy') as mock_client:
        mock_instance = Mock()
        mock_client.return_value = mock_instance
        yield mock_instance


@pytest.fixture
def mock_psutil():
    """Mock psutil process information."""
    mock_process = Mock()
    mock_process.pid = 1234
    mock_process.name.return_value = "test_process"
    mock_process.cmdline.return_value = ["test_process", "--arg"]
    mock_process.memory_info.return_value = Mock(rss=1024*1024)
    
    with patch('psutil.process_iter') as mock_iter:
        mock_iter.return_value = [mock_process]
        yield mock_process


@pytest.fixture
def sample_ioc_dir(temp_dir):
    """Create a sample IOC directory structure."""
    ioc_dir = os.path.join(temp_dir, "iocs")
    os.makedirs(ioc_dir)
    
    # Create sample IOC file
    ioc_file = os.path.join(ioc_dir, "test.ioc")
    with open(ioc_file, 'w') as f:
        f.write("""<?xml version="1.0" encoding="UTF-8"?>
<ioc xmlns="http://openioc.org/schemas/OpenIOC_1.1" id="test" version="1.1">
  <short_description>Test</short_description>
  <description>Test IOC</description>
</ioc>""")
    
    return ioc_dir


@pytest.fixture
def sample_conf_dir(temp_dir):
    """Create a sample configuration directory structure."""
    conf_dir = os.path.join(temp_dir, "confs")
    os.makedirs(conf_dir)
    
    # Create sample config file
    conf_file = os.path.join(conf_dir, "test.conf")
    with open(conf_file, 'w') as f:
        f.write("""[DEFAULT]
iocServer = localhost
serverPort = 8080
sslEnabled = True
""")
    
    return conf_dir


@pytest.fixture(autouse=True)
def reset_environment():
    """Reset environment variables before each test."""
    original_env = os.environ.copy()
    yield
    os.environ.clear()
    os.environ.update(original_env)