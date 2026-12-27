import pytest
from capo_networkmanager._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_networkmanager._rule_engine._endpoint_runtime import EndpointError
import re
import zapros

def test_for_region_aws_global_with_fips_disabled():
    """For region aws-global with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='aws-global', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-west-2.amazonaws.com'

def test_for_region_aws_us_gov_global_with_fips_d():
    """For region aws-us-gov-global with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='aws-us-gov-global', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-gov-west-1.amazonaws.com'

def test_for_custom_endpoint_with_region_set_and_():
    """For custom endpoint with region set and fips disabled and dualstack disabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False, Endpoint='https://example.com')
    result = resolve(params)
    assert result.url == 'https://example.com'

def test_for_custom_endpoint_with_region_not_set_():
    """For custom endpoint with region not set and fips disabled and dualstack disabled"""
    params = EndpointParams(UseFIPS=False, UseDualStack=False, Endpoint='https://example.com')
    result = resolve(params)
    assert result.url == 'https://example.com'

def test_for_custom_endpoint_with_fips_enabled_an():
    """For custom endpoint with fips enabled and dualstack disabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=True, UseDualStack=False, Endpoint='https://example.com')
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and custom endpoint are not supported')):
        resolve(params)

def test_for_custom_endpoint_with_fips_disabled_a():
    """For custom endpoint with fips disabled and dualstack enabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=True, Endpoint='https://example.com')
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Dualstack and custom endpoint are not supported')):
        resolve(params)

def test_missing_region():
    """Missing region"""
    params = EndpointParams()
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Missing Region')):
        resolve(params)

def test_networkmanager_case__aws_partition__regi():
    """NetworkManager case: AWS partition, region=us-east-1, dualstack = false, fips = false."""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-west-2.amazonaws.com'

def test_networkmanager_case__aws_partition__regi_2():
    """NetworkManager case: AWS partition, region=us-east-1, dualstack = true, fips = false."""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-west-2.api.aws'

def test_networkmanager_case__aws_partition__regi_3():
    """NetworkManager case: AWS partition, region=us-east-1, dualstack = false, fips = true."""
    params = EndpointParams(Region='us-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://networkmanager-fips.us-west-2.amazonaws.com'

def test_networkmanager_case__aws_partition__regi_4():
    """NetworkManager case: AWS partition, region=us-east-1, dualstack = true, fips = true."""
    params = EndpointParams(Region='us-east-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://networkmanager-fips.us-west-2.api.aws'

def test_networkmanager_case__aws_partition__regi_5():
    """NetworkManager case: AWS partition, region=us-west-2, dualstack = false, fips = false."""
    params = EndpointParams(Region='us-west-2', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-west-2.amazonaws.com'

def test_networkmanager_case__aws_partition__regi_6():
    """NetworkManager case: AWS partition, region=us-west-2, dualstack = true, fips = false."""
    params = EndpointParams(Region='us-west-2', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-west-2.api.aws'

def test_networkmanager_case__aws_partition__regi_7():
    """NetworkManager case: AWS partition, region=us-west-2, dualstack = false, fips = true."""
    params = EndpointParams(Region='us-west-2', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://networkmanager-fips.us-west-2.amazonaws.com'

def test_networkmanager_case__aws_partition__regi_8():
    """NetworkManager case: AWS partition, region=us-west-2, dualstack = true, fips = true."""
    params = EndpointParams(Region='us-west-2', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://networkmanager-fips.us-west-2.api.aws'

def test_networkmanager_case__govcloud_partition_():
    """NetworkManager case: GovCloud partition, region=us-gov-east-1, dualstack = false, fips = false."""
    params = EndpointParams(Region='us-gov-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-gov-west-1.amazonaws.com'

def test_networkmanager_case__govcloud_partition__2():
    """NetworkManager case: GovCloud partition, region=us-gov-east-1, dualstack = true, fips = false."""
    params = EndpointParams(Region='us-gov-east-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-gov-west-1.api.aws'

def test_networkmanager_case__govcloud_partition__3():
    """NetworkManager case: GovCloud partition, region=us-gov-east-1, dualstack = false, fips = true."""
    params = EndpointParams(Region='us-gov-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-gov-west-1.amazonaws.com'

def test_networkmanager_case__govcloud_partition__4():
    """NetworkManager case: GovCloud partition, region=us-gov-east-1, dualstack = true, fips = true."""
    params = EndpointParams(Region='us-gov-east-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-gov-west-1.api.aws'

def test_networkmanager_case__govcloud_partition__5():
    """NetworkManager case: GovCloud partition, region=us-gov-west-1, dualstack = false, fips = false."""
    params = EndpointParams(Region='us-gov-west-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-gov-west-1.amazonaws.com'

def test_networkmanager_case__govcloud_partition__6():
    """NetworkManager case: GovCloud partition, region=us-gov-west-1, dualstack = true, fips = false."""
    params = EndpointParams(Region='us-gov-west-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-gov-west-1.api.aws'

def test_networkmanager_case__govcloud_partition__7():
    """NetworkManager case: GovCloud partition, region=us-gov-west-1, dualstack = false, fips = true."""
    params = EndpointParams(Region='us-gov-west-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-gov-west-1.amazonaws.com'

def test_networkmanager_case__govcloud_partition__8():
    """NetworkManager case: GovCloud partition, region=us-gov-west-1, dualstack = true, fips = true."""
    params = EndpointParams(Region='us-gov-west-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-gov-west-1.api.aws'

def test_networkmanager_case__china_partition__re():
    """NetworkManager case: China partition, region=cn-north-1, dualstack = false, fips = false."""
    params = EndpointParams(Region='cn-north-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://networkmanager.cn-northwest-1.amazonaws.com.cn'

def test_networkmanager_case__china_partition__re_2():
    """NetworkManager case: China partition, region=cn-north-1, dualstack = true, fips = false."""
    params = EndpointParams(Region='cn-north-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://networkmanager.cn-northwest-1.api.amazonwebservices.com.cn'

def test_networkmanager_case__china_partition__re_3():
    """NetworkManager case: China partition, region=cn-north-1, dualstack = false, fips = true."""
    params = EndpointParams(Region='cn-north-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://networkmanager-fips.cn-northwest-1.amazonaws.com.cn'

def test_networkmanager_case__china_partition__re_4():
    """NetworkManager case: China partition, region=cn-north-1, dualstack = true, fips = true."""
    params = EndpointParams(Region='cn-north-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://networkmanager-fips.cn-northwest-1.api.amazonwebservices.com.cn'

def test_networkscope_operation_in_us_east_1__pla():
    """NetworkScope operation in us-east-1 (plain)"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False, NetworkAgentRegional=True)
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-east-1.amazonaws.com'

def test_networkscope_operation_in_us_east_1__dua():
    """NetworkScope operation in us-east-1 (dualstack)"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=True, NetworkAgentRegional=True)
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-east-1.api.aws'

def test_networkscope_operation_in_us_east_1__fip():
    """NetworkScope operation in us-east-1 (fips)"""
    params = EndpointParams(Region='us-east-1', UseFIPS=True, UseDualStack=False, NetworkAgentRegional=True)
    result = resolve(params)
    assert result.url == 'https://networkmanager-fips.us-east-1.amazonaws.com'

def test_networkscope_operation_in_us_east_1__fip_2():
    """NetworkScope operation in us-east-1 (fips+dualstack)"""
    params = EndpointParams(Region='us-east-1', UseFIPS=True, UseDualStack=True, NetworkAgentRegional=True)
    result = resolve(params)
    assert result.url == 'https://networkmanager-fips.us-east-1.api.aws'

def test_tag_operation_on_a_network_scope_arn_in_():
    """tag operation on a network-scope ARN in us-east-1 (plain)"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False, OperationType='TAGGING', ResourceARN='arn:aws:networkmanager:us-east-1:123456789012:network-scope/network-scope-0123456789abcdef0')
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-east-1.amazonaws.com'

def test_tag_operation_on_a_network_scope_arn_in__2():
    """tag operation on a network-scope ARN in us-east-1 (dualstack)"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=True, OperationType='TAGGING', ResourceARN='arn:aws:networkmanager:us-east-1:123456789012:network-scope/network-scope-0123456789abcdef0')
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-east-1.api.aws'

def test_tag_operation_on_a_network_scope_arn_in__3():
    """tag operation on a network-scope ARN in us-east-1 (fips)"""
    params = EndpointParams(Region='us-east-1', UseFIPS=True, UseDualStack=False, OperationType='TAGGING', ResourceARN='arn:aws:networkmanager:us-east-1:123456789012:network-scope/network-scope-0123456789abcdef0')
    result = resolve(params)
    assert result.url == 'https://networkmanager-fips.us-east-1.amazonaws.com'

def test_tag_operation_on_a_network_scope_arn_in__4():
    """tag operation on a network-scope ARN in us-east-1 (fips+dualstack)"""
    params = EndpointParams(Region='us-east-1', UseFIPS=True, UseDualStack=True, OperationType='TAGGING', ResourceARN='arn:aws:networkmanager:us-east-1:123456789012:network-scope/network-scope-0123456789abcdef0')
    result = resolve(params)
    assert result.url == 'https://networkmanager-fips.us-east-1.api.aws'

def test_networkscope_operation_in_a_region_with_():
    """NetworkScope operation in a Region with no front end yet still resolves regionally"""
    params = EndpointParams(Region='ca-central-1', UseFIPS=False, UseDualStack=False, NetworkAgentRegional=True)
    result = resolve(params)
    assert result.url == 'https://networkmanager.ca-central-1.amazonaws.com'

def test_tag_operation_on_a_network_scope_arn_in__5():
    """tag operation on a network-scope ARN in a Region with no front end yet still resolves regionally"""
    params = EndpointParams(Region='ca-central-1', UseFIPS=False, UseDualStack=False, OperationType='TAGGING', ResourceARN='arn:aws:networkmanager:ca-central-1:123456789012:network-scope/network-scope-0123456789abcdef0')
    result = resolve(params)
    assert result.url == 'https://networkmanager.ca-central-1.amazonaws.com'

def test_networkscope_operation_in_the_china_part():
    """NetworkScope operation in the China partition uses its own suffix"""
    params = EndpointParams(Region='cn-north-1', UseFIPS=False, UseDualStack=False, NetworkAgentRegional=True)
    result = resolve(params)
    assert result.url == 'https://networkmanager.cn-north-1.amazonaws.com.cn'

def test_networkscope_operation_in_govcloud_resol():
    """NetworkScope operation in GovCloud resolves regionally"""
    params = EndpointParams(Region='us-gov-west-1', UseFIPS=False, UseDualStack=False, NetworkAgentRegional=True)
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-gov-west-1.amazonaws.com'

def test_an_unflagged_operation_keeps_the_partiti():
    """An unflagged operation keeps the partition endpoint"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-west-2.amazonaws.com'

def test_a_tag_operation_on_a_global_network_arn_():
    """A tag operation on a global-network ARN is not ours"""
    params = EndpointParams(Region='eu-west-1', UseFIPS=False, UseDualStack=False, OperationType='TAGGING', ResourceARN='arn:aws:networkmanager::123456789012:global-network/global-network-0123456789abcdef0')
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-west-2.amazonaws.com'

def test_a_tag_operation_on_a_core_network_arn_is():
    """A tag operation on a core-network ARN is not ours"""
    params = EndpointParams(Region='eu-west-1', UseFIPS=False, UseDualStack=False, OperationType='TAGGING', ResourceARN='arn:aws:networkmanager::123456789012:core-network/core-network-0123456789abcdef0')
    result = resolve(params)
    assert result.url == 'https://networkmanager.us-west-2.amazonaws.com'

def test_networkscope_operation_with_a_region_tha():
    """NetworkScope operation with a Region that is not a valid host label"""
    params = EndpointParams(Region='not a valid DNS name', UseFIPS=False, UseDualStack=False, NetworkAgentRegional=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Region not a valid DNS name is not a valid host label')):
        resolve(params)

def test_tag_operation_on_a_network_scope_arn_wit():
    """Tag operation on a network-scope ARN with a Region that is not a valid host label"""
    params = EndpointParams(Region='not a valid DNS name', UseFIPS=False, UseDualStack=False, OperationType='TAGGING', ResourceARN='arn:aws:networkmanager:us-east-1:123456789012:network-scope/network-scope-0123456789abcdef0')
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Region not a valid DNS name is not a valid host label')):
        resolve(params)