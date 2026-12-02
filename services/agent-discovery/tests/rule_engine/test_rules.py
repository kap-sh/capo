import pytest
from capo_agent_discovery._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_agent_discovery._rule_engine._endpoint_runtime import EndpointError
import re
import zapros

def test_us_east_1_resolves_to_its_own_regional_e():
    """us-east-1 resolves to its own Regional endpoint and signs for us-east-1"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://agent-discovery.us-east-1.api.aws'

def test_ap_northeast_1_resolves_to_its_own_regio():
    """ap-northeast-1 resolves to its own Regional endpoint and signs for ap-northeast-1"""
    params = EndpointParams(Region='ap-northeast-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://agent-discovery.ap-northeast-1.api.aws'

def test_an_aws_region_where_agent_discovery_does():
    """An aws Region where Agent Discovery doesn't serve gets the standard pattern, not another Region's endpoint"""
    params = EndpointParams(Region='us-west-2', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://agent-discovery.us-west-2.amazonaws.com'

def test_eu_west_1_resolves_to_its_own_regional_e():
    """eu-west-1 resolves to its own Regional endpoint and signs for eu-west-1"""
    params = EndpointParams(Region='eu-west-1')
    result = resolve(params)
    assert result.url == 'https://agent-discovery.eu-west-1.api.aws'

def test_a_region_in_the_aws_cn_partition_gets_th():
    """A Region in the aws-cn partition gets the standard Regional pattern"""
    params = EndpointParams(Region='cn-north-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://agent-discovery.cn-north-1.amazonaws.com.cn'

def test_a_region_in_the_aws_us_gov_partition_get():
    """A Region in the aws-us-gov partition gets the standard Regional pattern, not the commercial global endpoint"""
    params = EndpointParams(Region='us-gov-west-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://agent-discovery.us-gov-west-1.amazonaws.com'

def test_fips_is_an_error():
    """FIPS is an error"""
    params = EndpointParams(Region='us-east-1', UseFIPS=True, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('FIPS is enabled but Agent Discovery does not have a FIPS endpoint')):
        resolve(params)

def test_dual_stack_resolves_to_the_same_regional():
    """Dual-stack resolves to the same Regional endpoint, which is already dual-stack"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://agent-discovery.us-east-1.api.aws'

def test_dual_stack_in_a_region_agent_discovery_d():
    """Dual-stack in a Region Agent Discovery doesn't serve gets the dual-stack standard pattern"""
    params = EndpointParams(Region='us-west-2', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://agent-discovery.us-west-2.api.aws'

def test_an_endpoint_override_wins_over_the_regio():
    """An endpoint override wins over the Region"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False, Endpoint='https://example.com')
    result = resolve(params)
    assert result.url == 'https://example.com'

def test_an_endpoint_override_needs_no_region():
    """An endpoint override needs no Region"""
    params = EndpointParams(UseFIPS=False, UseDualStack=False, Endpoint='https://example.com')
    result = resolve(params)
    assert result.url == 'https://example.com'

def test_an_endpoint_override_with_fips_is_an_err():
    """An endpoint override with FIPS is an error"""
    params = EndpointParams(Region='us-east-1', UseFIPS=True, UseDualStack=False, Endpoint='https://example.com')
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and custom endpoint are not supported')):
        resolve(params)

def test_an_endpoint_override_with_dual_stack_is_():
    """An endpoint override with dual-stack is an error"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=True, Endpoint='https://example.com')
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Dualstack and custom endpoint are not supported')):
        resolve(params)

def test_no_region_and_no_endpoint_override_is_an():
    """No Region and no endpoint override is an error"""
    params = EndpointParams(UseFIPS=False, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Missing Region')):
        resolve(params)