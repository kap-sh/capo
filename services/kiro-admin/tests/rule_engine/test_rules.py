import pytest
from capo_kiro_admin._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_kiro_admin._rule_engine._endpoint_runtime import EndpointError
import re
import zapros

def test_us_east_1_resolves_to_the_regional_endpo():
    """us-east-1 resolves to the regional endpoint"""
    params = EndpointParams(Region='us-east-1')
    result = resolve(params)
    assert result.url == 'https://management.us-east-1.kiro.dev'

def test_eu_central_1_resolves_to_the_regional_en():
    """eu-central-1 resolves to the regional endpoint"""
    params = EndpointParams(Region='eu-central-1')
    result = resolve(params)
    assert result.url == 'https://management.eu-central-1.kiro.dev'

def test_usedualstack_false_keeps_the_regional_en():
    """UseDualStack false keeps the regional endpoint"""
    params = EndpointParams(Region='us-east-1', UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://management.us-east-1.kiro.dev'

def test_us_east_1_with_usedualstack_resolves_to_():
    """us-east-1 with UseDualStack resolves to the dual-stack endpoint"""
    params = EndpointParams(Region='us-east-1', UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dualstack.management.us-east-1.kiro.dev'

def test_eu_central_1_with_usedualstack_resolves_():
    """eu-central-1 with UseDualStack resolves to the dual-stack endpoint"""
    params = EndpointParams(Region='eu-central-1', UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dualstack.management.eu-central-1.kiro.dev'

def test_us_west_2_with_usedualstack_is_an_error():
    """us-west-2 with UseDualStack is an error"""
    params = EndpointParams(Region='us-west-2', UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('DualStack is enabled but is not supported in this Region')):
        resolve(params)

def test_us_gov_west_1_with_usedualstack_is_an_er():
    """us-gov-west-1 with UseDualStack is an error"""
    params = EndpointParams(Region='us-gov-west-1', UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('DualStack is enabled but is not supported in this Region')):
        resolve(params)

def test_us_west_2_without_usedualstack_resolves_():
    """us-west-2 without UseDualStack resolves to the regional endpoint"""
    params = EndpointParams(Region='us-west-2', UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://management.us-west-2.kiro.dev'

def test_an_explicit_endpoint_with_usedualstack_i():
    """An explicit endpoint with UseDualStack is an error"""
    params = EndpointParams(Region='us-east-1', UseDualStack=True, Endpoint='https://example.com')
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Dualstack and custom endpoint are not supported')):
        resolve(params)

def test_an_explicit_endpoint_without_a_region_is():
    """An explicit endpoint without a Region is used as given"""
    params = EndpointParams(Endpoint='https://example.com')
    result = resolve(params)
    assert result.url == 'https://example.com'

def test_an_explicit_endpoint_with_usedualstack_f():
    """An explicit endpoint with UseDualStack false is used as given"""
    params = EndpointParams(Region='us-east-1', UseDualStack=False, Endpoint='https://example.com')
    result = resolve(params)
    assert result.url == 'https://example.com'

def test_usedualstack_false_without_a_region_is_a():
    """UseDualStack false without a Region is an error"""
    params = EndpointParams(UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Missing Region')):
        resolve(params)

def test_usedualstack_without_a_region_is_an_erro():
    """UseDualStack without a Region is an error"""
    params = EndpointParams(UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Missing Region')):
        resolve(params)

def test_an_explicit_endpoint_overrides_the_regio():
    """An explicit endpoint overrides the Region"""
    params = EndpointParams(Region='us-east-1', Endpoint='https://example.com')
    result = resolve(params)
    assert result.url == 'https://example.com'

def test_eusc_de_east_1_is_an_error_because_kiro_():
    """eusc-de-east-1 is an error because Kiro is not available in the European Sovereign Cloud"""
    params = EndpointParams(Region='eusc-de-east-1')
    with pytest.raises(EndpointError, match=re.escape('Kiro Admin is not available in the aws-eusc partition')):
        resolve(params)

def test_eusc_de_east_1_with_usedualstack_is_an_e():
    """eusc-de-east-1 with UseDualStack is an error because Kiro is not available in the European Sovereign Cloud"""
    params = EndpointParams(Region='eusc-de-east-1', UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Kiro Admin is not available in the aws-eusc partition')):
        resolve(params)

def test_an_explicit_endpoint_is_used_as_given_in():
    """An explicit endpoint is used as given in the aws-eusc partition"""
    params = EndpointParams(Region='eusc-de-east-1', Endpoint='https://example.com')
    result = resolve(params)
    assert result.url == 'https://example.com'

def test_an_explicit_endpoint_with_usedualstack_i_2():
    """An explicit endpoint with UseDualStack in the aws-eusc partition is an error"""
    params = EndpointParams(Region='eusc-de-east-1', UseDualStack=True, Endpoint='https://example.com')
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Dualstack and custom endpoint are not supported')):
        resolve(params)

def test_us_gov_west_1_resolves_to_the_regional_e():
    """us-gov-west-1 resolves to the regional endpoint"""
    params = EndpointParams(Region='us-gov-west-1')
    result = resolve(params)
    assert result.url == 'https://management.us-gov-west-1.kiro.dev'

def test_missing_region_and_endpoint_is_an_error():
    """Missing Region and endpoint is an error"""
    params = EndpointParams()
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Missing Region')):
        resolve(params)