import pytest
from capo_appconfigcloudextension._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_appconfigcloudextension._rule_engine._endpoint_runtime import EndpointError
import re
import zapros

def test_defaults_to_the_local_runtime_on_its_def():
    """Defaults to the local runtime on its default port"""
    params = EndpointParams()
    result = resolve(params)
    assert result.url == 'http://localhost:5333/appconfig'

def test_uses_the_endpoint_the_caller_set():
    """Uses the endpoint the caller set"""
    params = EndpointParams(Endpoint='http://localhost:6000/appconfig-dev')
    result = resolve(params)
    assert result.url == 'http://localhost:6000/appconfig-dev'