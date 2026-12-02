import pytest
from capo_apiportal._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_apiportal._rule_engine._endpoint_runtime import EndpointError
import re
import zapros

def test_commercial_region_resolves_to_the_dual_s():
    """Commercial region resolves to the dual-stack api.aws suffix by default"""
    params = EndpointParams(Region='us-west-2', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://apiportal.us-west-2.api.aws'

def test_commercial_fips_resolves_to_the_fips_dua():
    """Commercial FIPS resolves to the FIPS dual-stack api.aws host"""
    params = EndpointParams(Region='us-west-2', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://apiportal-fips.us-west-2.api.aws'

def test_explicitly_requesting_dual_stack_in_a_co():
    """Explicitly requesting dual-stack in a commercial region"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://apiportal.us-east-1.api.aws'

def test_iso__aws_iso__advertises_a_dual_stack_su():
    """ISO (aws-iso) advertises a dual-stack suffix, so the default resolves to its api.aws.* host"""
    params = EndpointParams(Region='us-iso-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://apiportal.us-iso-east-1.api.aws.ic.gov'

def test_iso_b__aws_iso_b__advertises_a_dual_stac():
    """ISO-B (aws-iso-b) advertises a dual-stack suffix, so the default resolves to its api.aws.* host"""
    params = EndpointParams(Region='us-isob-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://apiportal.us-isob-east-1.api.aws.scloud'

def test_explicit_dual_stack_in_an_iso_partition_():
    """Explicit dual-stack in an ISO partition resolves to its api.aws.* suffix (ISO supports dual-stack)"""
    params = EndpointParams(Region='us-iso-east-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://apiportal.us-iso-east-1.api.aws.ic.gov'

def test_a_custom_endpoint_override_is_used_verba():
    """A custom endpoint override is used verbatim"""
    params = EndpointParams(Region='us-west-2', Endpoint='https://example.com', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://example.com'

def test_missing_region_is_an_error():
    """Missing Region is an error"""
    params = EndpointParams(UseFIPS=False, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Missing Region')):
        resolve(params)