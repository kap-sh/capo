import pytest
from capo_dynamodb._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_dynamodb._rule_engine._endpoint_runtime import EndpointError
import re
import zapros

def test_for_region_af_south_1_with_fips_disabled():
    """For region af-south-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='af-south-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.af-south-1.amazonaws.com'

def test_for_region_ap_east_1_with_fips_disabled_():
    """For region ap-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='ap-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.ap-east-1.amazonaws.com'

def test_for_region_ap_northeast_1_with_fips_disa():
    """For region ap-northeast-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='ap-northeast-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.ap-northeast-1.amazonaws.com'

def test_for_region_ap_northeast_2_with_fips_disa():
    """For region ap-northeast-2 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='ap-northeast-2', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.ap-northeast-2.amazonaws.com'

def test_for_region_ap_northeast_3_with_fips_disa():
    """For region ap-northeast-3 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='ap-northeast-3', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.ap-northeast-3.amazonaws.com'

def test_for_region_ap_south_1_with_fips_disabled():
    """For region ap-south-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='ap-south-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.ap-south-1.amazonaws.com'

def test_for_region_ap_southeast_1_with_fips_disa():
    """For region ap-southeast-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='ap-southeast-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.ap-southeast-1.amazonaws.com'

def test_for_region_ap_southeast_2_with_fips_disa():
    """For region ap-southeast-2 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='ap-southeast-2', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.ap-southeast-2.amazonaws.com'

def test_for_region_ap_southeast_3_with_fips_disa():
    """For region ap-southeast-3 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='ap-southeast-3', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.ap-southeast-3.amazonaws.com'

def test_for_region_ca_central_1_with_fips_disabl():
    """For region ca-central-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='ca-central-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.ca-central-1.amazonaws.com'

def test_for_region_ca_central_1_with_fips_enable():
    """For region ca-central-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='ca-central-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.ca-central-1.amazonaws.com'

def test_for_region_eu_central_1_with_fips_disabl():
    """For region eu-central-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='eu-central-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.eu-central-1.amazonaws.com'

def test_for_region_eu_north_1_with_fips_disabled():
    """For region eu-north-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='eu-north-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.eu-north-1.amazonaws.com'

def test_for_region_eu_south_1_with_fips_disabled():
    """For region eu-south-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='eu-south-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.eu-south-1.amazonaws.com'

def test_for_region_eu_west_1_with_fips_disabled_():
    """For region eu-west-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='eu-west-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.eu-west-1.amazonaws.com'

def test_for_region_eu_west_2_with_fips_disabled_():
    """For region eu-west-2 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='eu-west-2', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.eu-west-2.amazonaws.com'

def test_for_region_eu_west_3_with_fips_disabled_():
    """For region eu-west-3 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='eu-west-3', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.eu-west-3.amazonaws.com'

def test_for_region_local_with_fips_disabled_and_():
    """For region local with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='local', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'http://localhost:8000'

def test_for_region_me_south_1_with_fips_disabled():
    """For region me-south-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='me-south-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.me-south-1.amazonaws.com'

def test_for_region_sa_east_1_with_fips_disabled_():
    """For region sa-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='sa-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.sa-east-1.amazonaws.com'

def test_for_region_us_east_1_with_fips_disabled_():
    """For region us-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test_for_region_us_east_1_with_fips_enabled_a():
    """For region us-east-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-east-1.amazonaws.com'

def test_for_region_us_east_2_with_fips_disabled_():
    """For region us-east-2 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-east-2', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-2.amazonaws.com'

def test_for_region_us_east_2_with_fips_enabled_a():
    """For region us-east-2 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-east-2', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-east-2.amazonaws.com'

def test_for_region_us_west_1_with_fips_disabled_():
    """For region us-west-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-west-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-west-1.amazonaws.com'

def test_for_region_us_west_1_with_fips_enabled_a():
    """For region us-west-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-west-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-west-1.amazonaws.com'

def test_for_region_us_west_2_with_fips_disabled_():
    """For region us-west-2 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-west-2', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-west-2.amazonaws.com'

def test_for_region_us_west_2_with_fips_enabled_a():
    """For region us-west-2 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-west-2', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-west-2.amazonaws.com'

def test_for_region_us_east_1_with_fips_enabled_a_2():
    """For region us-east-1 with FIPS enabled and DualStack enabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-east-1.api.aws'

def test_for_region_us_east_1_with_fips_disabled__2():
    """For region us-east-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.api.aws'

def test_for_region_cn_north_1_with_fips_disabled():
    """For region cn-north-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='cn-north-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.cn-north-1.amazonaws.com.cn'

def test_for_region_cn_northwest_1_with_fips_disa():
    """For region cn-northwest-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='cn-northwest-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.cn-northwest-1.amazonaws.com.cn'

def test_for_region_cn_north_1_with_fips_enabled_():
    """For region cn-north-1 with FIPS enabled and DualStack enabled"""
    params = EndpointParams(Region='cn-north-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.cn-north-1.api.amazonwebservices.com.cn'

def test_for_region_cn_north_1_with_fips_enabled__2():
    """For region cn-north-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='cn-north-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.cn-north-1.amazonaws.com.cn'

def test_for_region_cn_north_1_with_fips_disabled_2():
    """For region cn-north-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='cn-north-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb.cn-north-1.api.amazonwebservices.com.cn'

def test_for_region_us_gov_east_1_with_fips_disab():
    """For region us-gov-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-gov-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-gov-east-1.amazonaws.com'

def test_for_region_us_gov_east_1_with_fips_enabl():
    """For region us-gov-east-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-gov-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-gov-east-1.amazonaws.com'

def test_for_region_us_gov_west_1_with_fips_disab():
    """For region us-gov-west-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-gov-west-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-gov-west-1.amazonaws.com'

def test_for_region_us_gov_west_1_with_fips_enabl():
    """For region us-gov-west-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-gov-west-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-gov-west-1.amazonaws.com'

def test_for_region_us_gov_east_1_with_fips_enabl_2():
    """For region us-gov-east-1 with FIPS enabled and DualStack enabled"""
    params = EndpointParams(Region='us-gov-east-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-gov-east-1.api.aws'

def test_for_region_us_gov_east_1_with_fips_disab_2():
    """For region us-gov-east-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='us-gov-east-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-gov-east-1.api.aws'

def test_for_region_us_iso_east_1_with_fips_disab():
    """For region us-iso-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-iso-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-iso-east-1.c2s.ic.gov'

def test_for_region_us_iso_west_1_with_fips_disab():
    """For region us-iso-west-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-iso-west-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-iso-west-1.c2s.ic.gov'

def test_for_region_us_iso_east_1_with_fips_enabl():
    """For region us-iso-east-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-iso-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-iso-east-1.c2s.ic.gov'

def test_for_region_us_isob_east_1_with_fips_disa():
    """For region us-isob-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-isob-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-isob-east-1.sc2s.sgov.gov'

def test_for_region_us_isob_east_1_with_fips_enab():
    """For region us-isob-east-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-isob-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-isob-east-1.sc2s.sgov.gov'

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

def test__accountid_111111111111__region_us_east_():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false, Endpoint=https://example.com}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False, Endpoint='https://example.com')
    result = resolve(params)
    assert result.url == 'https://example.com'

def test__accountid_111111111111__region_us_east__2():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true, Endpoint=https://example.com}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True, Endpoint='https://example.com')
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Dualstack and custom endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_east__3():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false, Endpoint=https://example.com}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False, Endpoint='https://example.com')
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and custom endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_east__4():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true, Endpoint=https://example.com}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True, Endpoint='https://example.com')
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and custom endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_east__5():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false, Endpoint=https://example.com}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False, Endpoint='https://example.com')
    result = resolve(params)
    assert result.url == 'https://example.com'

def test__accountid_111111111111__region_us_east__6():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true, Endpoint=https://example.com}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True, Endpoint='https://example.com')
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Dualstack and custom endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_east__7():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false, Endpoint=https://example.com}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False, Endpoint='https://example.com')
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and custom endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_east__8():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true, Endpoint=https://example.com}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True, Endpoint='https://example.com')
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and custom endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_east__9():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false, Endpoint=https://example.com}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False, Endpoint='https://example.com')
    result = resolve(params)
    assert result.url == 'https://example.com'

def test__accountid_111111111111__region_us_east__10():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true, Endpoint=https://example.com}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True, Endpoint='https://example.com')
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Dualstack and custom endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_east__11():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false, Endpoint=https://example.com}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False, Endpoint='https://example.com')
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and custom endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_east__12():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true, Endpoint=https://example.com}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True, Endpoint='https://example.com')
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and custom endpoint are not supported')):
        resolve(params)

def test__endpoint_https___dynamodb_cn_north_1_ap():
    """{Endpoint=https://dynamodb.cn-north-1.api.amazonwebservices.com.cn, Region=cn-north-1, AccountIdEndpointMode=preferred}"""
    params = EndpointParams(Endpoint='https://dynamodb.cn-north-1.api.amazonwebservices.com.cn', Region='cn-north-1', AccountIdEndpointMode='preferred')
    with pytest.raises(EndpointError, match=re.escape('Endpoint override is not supported for dual-stack endpoints. Please enable dual-stack functionality by enabling the configuration. For more details, see: https://docs.aws.amazon.com/sdkref/latest/guide/feature-endpoints.html')):
        resolve(params)

def test__endpoint_https___dynamodb_us_gov_east_1():
    """{Endpoint=https://dynamodb.us-gov-east-1.api.aws, Region=us-gov-east-1, AccountIdEndpointMode=preferred}"""
    params = EndpointParams(Endpoint='https://dynamodb.us-gov-east-1.api.aws', Region='us-gov-east-1', AccountIdEndpointMode='preferred')
    with pytest.raises(EndpointError, match=re.escape('Endpoint override is not supported for dual-stack endpoints. Please enable dual-stack functionality by enabling the configuration. For more details, see: https://docs.aws.amazon.com/sdkref/latest/guide/feature-endpoints.html')):
        resolve(params)

def test__endpoint_https___dynamodb_us_east_1_api():
    """{Endpoint=https://dynamodb.us-east-1.api.aws, Region=us-east-1, AccountIdEndpointMode=preferred}"""
    params = EndpointParams(Endpoint='https://dynamodb.us-east-1.api.aws', Region='us-east-1', AccountIdEndpointMode='preferred')
    with pytest.raises(EndpointError, match=re.escape('Endpoint override is not supported for dual-stack endpoints. Please enable dual-stack functionality by enabling the configuration. For more details, see: https://docs.aws.amazon.com/sdkref/latest/guide/feature-endpoints.html')):
        resolve(params)

def test__endpoint_https___111111111111_ddb_us_ea():
    """{Endpoint=https://111111111111.ddb.us-east-1.api.aws, Region=us-east-1, AccountIdEndpointMode=preferred}"""
    params = EndpointParams(Endpoint='https://111111111111.ddb.us-east-1.api.aws', Region='us-east-1', AccountIdEndpointMode='preferred')
    result = resolve(params)
    assert result.url == 'https://111111111111.ddb.us-east-1.api.aws'

def test__endpoint_https___vpce_1a2b3c4d_5e6f_dyn():
    """{Endpoint=https://vpce-1a2b3c4d-5e6f.dynamodb.us-east-1.vpce.api.aws, Region=us-east-1, AccountIdEndpointMode=preferred}"""
    params = EndpointParams(Endpoint='https://vpce-1a2b3c4d-5e6f.dynamodb.us-east-1.vpce.api.aws', Region='us-east-1', AccountIdEndpointMode='preferred')
    result = resolve(params)
    assert result.url == 'https://vpce-1a2b3c4d-5e6f.dynamodb.us-east-1.vpce.api.aws'

def test__endpoint_https___dynamodb_eu_west_1_api():
    """{Endpoint=https://dynamodb.eu-west-1.api.aws, Region=eu-west-1, AccountIdEndpointMode=preferred}"""
    params = EndpointParams(Endpoint='https://dynamodb.eu-west-1.api.aws', Region='eu-west-1', AccountIdEndpointMode='preferred')
    with pytest.raises(EndpointError, match=re.escape('Endpoint override is not supported for dual-stack endpoints. Please enable dual-stack functionality by enabling the configuration. For more details, see: https://docs.aws.amazon.com/sdkref/latest/guide/feature-endpoints.html')):
        resolve(params)

def test__endpoint_https___dynamodb_us_west_2_api():
    """{Endpoint=https://dynamodb.us-west-2.api.aws, Region=us-west-2, AccountIdEndpointMode=preferred}"""
    params = EndpointParams(Endpoint='https://dynamodb.us-west-2.api.aws', Region='us-west-2', AccountIdEndpointMode='preferred')
    with pytest.raises(EndpointError, match=re.escape('Endpoint override is not supported for dual-stack endpoints. Please enable dual-stack functionality by enabling the configuration. For more details, see: https://docs.aws.amazon.com/sdkref/latest/guide/feature-endpoints.html')):
        resolve(params)

def test__endpoint_https___dynamodb_us_east_1_api_2():
    """{Endpoint=https://dynamodb.us-east-1.api.aws/, Region=us-east-1, AccountIdEndpointMode=preferred}"""
    params = EndpointParams(Endpoint='https://dynamodb.us-east-1.api.aws/', Region='us-east-1', AccountIdEndpointMode='preferred')
    with pytest.raises(EndpointError, match=re.escape('Endpoint override is not supported for dual-stack endpoints. Please enable dual-stack functionality by enabling the configuration. For more details, see: https://docs.aws.amazon.com/sdkref/latest/guide/feature-endpoints.html')):
        resolve(params)

def test__accountid_111111111111__region_local__a():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'http://localhost:8000'

def test__accountid_111111111111__region_local__a_2():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Dualstack and local endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_local__a_3():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and local endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_local__a_4():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and local endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_local__a_5():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'http://localhost:8000'

def test__accountid_111111111111__region_local__a_6():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Dualstack and local endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_local__a_7():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and local endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_local__a_8():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and local endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_local__a_9():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'http://localhost:8000'

def test__accountid_111111111111__region_local__a_10():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Dualstack and local endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_local__a_11():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and local endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_local__a_12():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and local endpoint are not supported')):
        resolve(params)

def test__usefips_false__usedualstack_false_():
    """{UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(UseFIPS=False, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Missing Region')):
        resolve(params)

def test__region_us_east_1__accountidendpointmode():
    """{Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false, ResourceArn=arn:aws:dynamodb:us-east-1:not_an_account:table/table_name}"""
    params = EndpointParams(Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False, ResourceArn='arn:aws:dynamodb:us-east-1:not_an_account:table/table_name')
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__region_us_east_1__accountidendpointmode_2():
    """{Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_east__13():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://111111111111.ddb.us-east-1.amazonaws.com'

def test__accountid___region_us_east_1__accountid():
    """{AccountId=, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Credentials-sourced account ID parameter is invalid')):
        resolve(params)

def test__resourcearn_arn_aws_dynamodb_us_east_1_():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://222222222222.ddb.us-east-1.amazonaws.com'

def test__resourcearn___region_us_east_1__account():
    """{ResourceArn=, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__resourcearnlist_____region_us_east_1__a():
    """{ResourceArnList=[], Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=[], Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_dynamodb_af_south_1():
    """{ResourceArn=arn:aws:dynamodb:af-south-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:af-south-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_s3_us_east_1_222222():
    """{ResourceArn=arn:aws:s3:us-east-1:222222222222:stream/testStream, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws:s3:us-east-1:222222222222:stream/testStream', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__resourcearnlist__arn_aws_dynamodb_us_ea():
    """{ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://333333333333.ddb.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_dynamodb_us_east_1__2():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://222222222222.ddb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearnlist():
    """{AccountId=111111111111, ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://333333333333.ddb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearn_arn():
    """{AccountId=111111111111, ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://222222222222.ddb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearn_arn_2():
    """{AccountId=111111111111, ResourceArn=arn:aws:dynamodb:af-south-1:222222222222:table/table_name, ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArn='arn:aws:dynamodb:af-south-1:222222222222:table/table_name', ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://333333333333.ddb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearn_arn_3():
    """{AccountId=111111111111, ResourceArn=arn:aws:s3:us-east-1:222222222222:stream/testStream, ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArn='arn:aws:s3:us-east-1:222222222222:stream/testStream', ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://333333333333.ddb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearn_arn_4():
    """{AccountId=111111111111, ResourceArn=arn:aws:s3:af-south-1:222222222222:stream/testStream, ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArn='arn:aws:s3:af-south-1:222222222222:stream/testStream', ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://333333333333.ddb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearn_arn_5():
    """{AccountId=111111111111, ResourceArn=arn:aws:s3:af-south-1:222222222222:stream/testStream, ResourceArnList=[arn:aws:s3:us-east-1:333333333333:stream/testStream], Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArn='arn:aws:s3:af-south-1:222222222222:stream/testStream', ResourceArnList=['arn:aws:s3:us-east-1:333333333333:stream/testStream'], Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://111111111111.ddb.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_s3_af_south_1_22222():
    """{ResourceArn=arn:aws:s3:af-south-1:222222222222:stream/testStream, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws:s3:af-south-1:222222222222:stream/testStream', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearn_arn_6():
    """{AccountId=111111111111, ResourceArn=arn:aws:dynamodb:af-south-1:222222222222:table/table_name, ResourceArnList=[arn:aws:dynamodb:af-south-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArn='arn:aws:dynamodb:af-south-1:222222222222:table/table_name', ResourceArnList=['arn:aws:dynamodb:af-south-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://111111111111.ddb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearn_arn_7():
    """{AccountId=111111111111, ResourceArn=arn:aws:s3:us-east-1:222222222222:stream/testStream, ResourceArnList=[arn:aws:s3:us-east-1:333333333333:stream/testStream], Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArn='arn:aws:s3:us-east-1:222222222222:stream/testStream', ResourceArnList=['arn:aws:s3:us-east-1:333333333333:stream/testStream'], Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://111111111111.ddb.us-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_east__14():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://111111111111.ddb.us-east-1.api.aws'

def test__resourcearn_arn_aws_dynamodb_us_east_1__3():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://222222222222.ddb.us-east-1.api.aws'

def test__resourcearnlist__arn_aws_dynamodb_us_ea_2():
    """{ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://333333333333.ddb.us-east-1.api.aws'

def test__accountid_111111111111__region_us_east__15():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_dynamodb_us_east_1__4():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-east-1.amazonaws.com'

def test__resourcearnlist__arn_aws_dynamodb_us_ea_3():
    """{ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_east__16():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-east-1.api.aws'

def test__resourcearn_arn_aws_dynamodb_us_east_1__5():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-east-1.api.aws'

def test__resourcearnlist__arn_aws_dynamodb_us_ea_4():
    """{ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-east-1.api.aws'

def test__region_us_east_1__accountidendpointmode_3():
    """{Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_east__17():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__accountid___region_us_east_1__accountid_2():
    """{AccountId=, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_dynamodb_us_east_1__6():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__resourcearn___region_us_east_1__account_2():
    """{ResourceArn=, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__resourcearnlist_____region_us_east_1__a_2():
    """{ResourceArnList=[], Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=[], Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_dynamodb_af_south_1_2():
    """{ResourceArn=arn:aws:dynamodb:af-south-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:af-south-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_s3_us_east_1_222222_2():
    """{ResourceArn=arn:aws:s3:us-east-1:222222222222:stream/testStream, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws:s3:us-east-1:222222222222:stream/testStream', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__resourcearnlist__arn_aws_dynamodb_us_ea_5():
    """{ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_dynamodb_us_east_1__7():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearnlist_2():
    """{AccountId=111111111111, ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearn_arn_8():
    """{AccountId=111111111111, ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearn_arn_9():
    """{AccountId=111111111111, ResourceArn=arn:aws:dynamodb:af-south-1:222222222222:table/table_name, ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArn='arn:aws:dynamodb:af-south-1:222222222222:table/table_name', ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearn_arn_10():
    """{AccountId=111111111111, ResourceArn=arn:aws:s3:us-east-1:222222222222:stream/testStream, ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArn='arn:aws:s3:us-east-1:222222222222:stream/testStream', ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearn_arn_11():
    """{AccountId=111111111111, ResourceArn=arn:aws:s3:af-south-1:222222222222:stream/testStream, ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArn='arn:aws:s3:af-south-1:222222222222:stream/testStream', ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearn_arn_12():
    """{AccountId=111111111111, ResourceArn=arn:aws:s3:af-south-1:222222222222:stream/testStream, ResourceArnList=[arn:aws:s3:us-east-1:333333333333:stream/testStream], Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArn='arn:aws:s3:af-south-1:222222222222:stream/testStream', ResourceArnList=['arn:aws:s3:us-east-1:333333333333:stream/testStream'], Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_s3_af_south_1_22222_2():
    """{ResourceArn=arn:aws:s3:af-south-1:222222222222:stream/testStream, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws:s3:af-south-1:222222222222:stream/testStream', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearn_arn_13():
    """{AccountId=111111111111, ResourceArn=arn:aws:dynamodb:af-south-1:222222222222:table/table_name, ResourceArnList=[arn:aws:dynamodb:af-south-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArn='arn:aws:dynamodb:af-south-1:222222222222:table/table_name', ResourceArnList=['arn:aws:dynamodb:af-south-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearn_arn_14():
    """{AccountId=111111111111, ResourceArn=arn:aws:s3:us-east-1:222222222222:stream/testStream, ResourceArnList=[arn:aws:s3:us-east-1:333333333333:stream/testStream], Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArn='arn:aws:s3:us-east-1:222222222222:stream/testStream', ResourceArnList=['arn:aws:s3:us-east-1:333333333333:stream/testStream'], Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_east__18():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.api.aws'

def test__resourcearn_arn_aws_dynamodb_us_east_1__8():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.api.aws'

def test__resourcearnlist__arn_aws_dynamodb_us_ea_6():
    """{ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-east-1.api.aws'

def test__accountid_111111111111__region_us_east__19():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_dynamodb_us_east_1__9():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-east-1.amazonaws.com'

def test__resourcearnlist__arn_aws_dynamodb_us_ea_7():
    """{ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_east__20():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-east-1.api.aws'

def test__resourcearn_arn_aws_dynamodb_us_east_1__10():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-east-1.api.aws'

def test__resourcearnlist__arn_aws_dynamodb_us_ea_8():
    """{ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-east-1.api.aws'

def test__region_us_east_1__accountidendpointmode_4():
    """{Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('AccountIdEndpointMode is required but no AccountID was provided or able to be loaded')):
        resolve(params)

def test__accountid_111111111111__region_us_east__21():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://111111111111.ddb.us-east-1.amazonaws.com'

def test__accountid___region_us_east_1__accountid_3():
    """{AccountId=, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Credentials-sourced account ID parameter is invalid')):
        resolve(params)

def test__resourcearn_arn_aws_dynamodb_us_east_1__11():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://222222222222.ddb.us-east-1.amazonaws.com'

def test__resourcearn___region_us_east_1__account_3():
    """{ResourceArn=, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('AccountIdEndpointMode is required but no AccountID was provided or able to be loaded')):
        resolve(params)

def test__resourcearnlist_____region_us_east_1__a_3():
    """{ResourceArnList=[], Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=[], Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('AccountIdEndpointMode is required but no AccountID was provided or able to be loaded')):
        resolve(params)

def test__resourcearn_arn_aws_dynamodb_af_south_1_3():
    """{ResourceArn=arn:aws:dynamodb:af-south-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:af-south-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('AccountIdEndpointMode is required but no AccountID was provided or able to be loaded')):
        resolve(params)

def test__resourcearn_arn_aws_s3_us_east_1_222222_3():
    """{ResourceArn=arn:aws:s3:us-east-1:222222222222:stream/testStream, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws:s3:us-east-1:222222222222:stream/testStream', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('AccountIdEndpointMode is required but no AccountID was provided or able to be loaded')):
        resolve(params)

def test__resourcearnlist__arn_aws_dynamodb_us_ea_9():
    """{ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://333333333333.ddb.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_dynamodb_us_east_1__12():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://222222222222.ddb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearnlist_3():
    """{AccountId=111111111111, ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://333333333333.ddb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearn_arn_15():
    """{AccountId=111111111111, ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://222222222222.ddb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearn_arn_16():
    """{AccountId=111111111111, ResourceArn=arn:aws:dynamodb:af-south-1:222222222222:table/table_name, ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArn='arn:aws:dynamodb:af-south-1:222222222222:table/table_name', ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://333333333333.ddb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearn_arn_17():
    """{AccountId=111111111111, ResourceArn=arn:aws:s3:us-east-1:222222222222:stream/testStream, ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArn='arn:aws:s3:us-east-1:222222222222:stream/testStream', ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://333333333333.ddb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearn_arn_18():
    """{AccountId=111111111111, ResourceArn=arn:aws:s3:af-south-1:222222222222:stream/testStream, ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArn='arn:aws:s3:af-south-1:222222222222:stream/testStream', ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://333333333333.ddb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearn_arn_19():
    """{AccountId=111111111111, ResourceArn=arn:aws:s3:af-south-1:222222222222:stream/testStream, ResourceArnList=[arn:aws:s3:us-east-1:333333333333:stream/testStream], Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArn='arn:aws:s3:af-south-1:222222222222:stream/testStream', ResourceArnList=['arn:aws:s3:us-east-1:333333333333:stream/testStream'], Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://111111111111.ddb.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_s3_af_south_1_22222_3():
    """{ResourceArn=arn:aws:s3:af-south-1:222222222222:stream/testStream, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws:s3:af-south-1:222222222222:stream/testStream', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('AccountIdEndpointMode is required but no AccountID was provided or able to be loaded')):
        resolve(params)

def test__accountid_111111111111__resourcearn_arn_20():
    """{AccountId=111111111111, ResourceArn=arn:aws:dynamodb:af-south-1:222222222222:table/table_name, ResourceArnList=[arn:aws:dynamodb:af-south-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArn='arn:aws:dynamodb:af-south-1:222222222222:table/table_name', ResourceArnList=['arn:aws:dynamodb:af-south-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://111111111111.ddb.us-east-1.amazonaws.com'

def test__accountid_111111111111__resourcearn_arn_21():
    """{AccountId=111111111111, ResourceArn=arn:aws:s3:us-east-1:222222222222:stream/testStream, ResourceArnList=[arn:aws:s3:us-east-1:333333333333:stream/testStream], Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', ResourceArn='arn:aws:s3:us-east-1:222222222222:stream/testStream', ResourceArnList=['arn:aws:s3:us-east-1:333333333333:stream/testStream'], Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://111111111111.ddb.us-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_east__22():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://111111111111.ddb.us-east-1.api.aws'

def test__resourcearn_arn_aws_dynamodb_us_east_1__13():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://222222222222.ddb.us-east-1.api.aws'

def test__resourcearnlist__arn_aws_dynamodb_us_ea_10():
    """{ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://333333333333.ddb.us-east-1.api.aws'

def test__accountid_111111111111__region_us_east__23():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearn_arn_aws_dynamodb_us_east_1__14():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearnlist__arn_aws_dynamodb_us_ea_11():
    """{ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_east__24():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearn_arn_aws_dynamodb_us_east_1__15():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearnlist__arn_aws_dynamodb_us_ea_12():
    """{ResourceArnList=[arn:aws:dynamodb:us-east-1:333333333333:table/table_name], Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws:dynamodb:us-east-1:333333333333:table/table_name'], Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__region_us_new_1__accountidendpointmode_():
    """{Region=us-new-1, AccountIdEndpointMode=preferred, AccountId=111111111111, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(Region='us-new-1', AccountIdEndpointMode='preferred', AccountId='111111111111', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://111111111111.ddb.us-new-1.amazonaws.com'

def test__accountid_111111111111__region_cn_north():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://111111111111.ddb.cn-north-1.amazonaws.com.cn'

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://222222222222.ddb.cn-north-1.amazonaws.com.cn'

def test__resourcearnlist__arn_aws_cn_dynamodb_cn():
    """{ResourceArnList=[arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name], Region=cn-north-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name'], Region='cn-north-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://333333333333.ddb.cn-north-1.amazonaws.com.cn'

def test__accountid_111111111111__region_cn_north_2():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://111111111111.ddb.cn-north-1.api.amazonwebservices.com.cn'

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_2():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://222222222222.ddb.cn-north-1.api.amazonwebservices.com.cn'

def test__resourcearnlist__arn_aws_cn_dynamodb_cn_2():
    """{ResourceArnList=[arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name], Region=cn-north-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name'], Region='cn-north-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://333333333333.ddb.cn-north-1.api.amazonwebservices.com.cn'

def test__accountid_111111111111__region_cn_north_3():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.cn-north-1.amazonaws.com.cn'

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_3():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.cn-north-1.amazonaws.com.cn'

def test__resourcearnlist__arn_aws_cn_dynamodb_cn_3():
    """{ResourceArnList=[arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name], Region=cn-north-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name'], Region='cn-north-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.cn-north-1.amazonaws.com.cn'

def test__accountid_111111111111__region_cn_north_4():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.cn-north-1.api.amazonwebservices.com.cn'

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_4():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.cn-north-1.api.amazonwebservices.com.cn'

def test__resourcearnlist__arn_aws_cn_dynamodb_cn_4():
    """{ResourceArnList=[arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name], Region=cn-north-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name'], Region='cn-north-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.cn-north-1.api.amazonwebservices.com.cn'

def test__accountid_111111111111__region_cn_north_5():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.cn-north-1.amazonaws.com.cn'

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_5():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.cn-north-1.amazonaws.com.cn'

def test__resourcearnlist__arn_aws_cn_dynamodb_cn_5():
    """{ResourceArnList=[arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name], Region=cn-north-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name'], Region='cn-north-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.cn-north-1.amazonaws.com.cn'

def test__accountid_111111111111__region_cn_north_6():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb.cn-north-1.api.amazonwebservices.com.cn'

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_6():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb.cn-north-1.api.amazonwebservices.com.cn'

def test__resourcearnlist__arn_aws_cn_dynamodb_cn_6():
    """{ResourceArnList=[arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name], Region=cn-north-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name'], Region='cn-north-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb.cn-north-1.api.amazonwebservices.com.cn'

def test__accountid_111111111111__region_cn_north_7():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.cn-north-1.amazonaws.com.cn'

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_7():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.cn-north-1.amazonaws.com.cn'

def test__resourcearnlist__arn_aws_cn_dynamodb_cn_7():
    """{ResourceArnList=[arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name], Region=cn-north-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name'], Region='cn-north-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.cn-north-1.amazonaws.com.cn'

def test__accountid_111111111111__region_cn_north_8():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.cn-north-1.api.amazonwebservices.com.cn'

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_8():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.cn-north-1.api.amazonwebservices.com.cn'

def test__resourcearnlist__arn_aws_cn_dynamodb_cn_8():
    """{ResourceArnList=[arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name], Region=cn-north-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name'], Region='cn-north-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.cn-north-1.api.amazonwebservices.com.cn'

def test__accountid_111111111111__region_cn_north_9():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://111111111111.ddb.cn-north-1.amazonaws.com.cn'

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_9():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://222222222222.ddb.cn-north-1.amazonaws.com.cn'

def test__resourcearnlist__arn_aws_cn_dynamodb_cn_9():
    """{ResourceArnList=[arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name], Region=cn-north-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name'], Region='cn-north-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://333333333333.ddb.cn-north-1.amazonaws.com.cn'

def test__accountid_111111111111__region_cn_north_10():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://111111111111.ddb.cn-north-1.api.amazonwebservices.com.cn'

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_10():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://222222222222.ddb.cn-north-1.api.amazonwebservices.com.cn'

def test__resourcearnlist__arn_aws_cn_dynamodb_cn_10():
    """{ResourceArnList=[arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name], Region=cn-north-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name'], Region='cn-north-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://333333333333.ddb.cn-north-1.api.amazonwebservices.com.cn'

def test__accountid_111111111111__region_cn_north_11():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_11():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearnlist__arn_aws_cn_dynamodb_cn_11():
    """{ResourceArnList=[arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name], Region=cn-north-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name'], Region='cn-north-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__accountid_111111111111__region_cn_north_12():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_12():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearnlist__arn_aws_cn_dynamodb_cn_12():
    """{ResourceArnList=[arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name], Region=cn-north-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws-cn:dynamodb:cn-north-1:333333333333:table/table_name'], Region='cn-north-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__region_cn_new_1__accountidendpointmode_():
    """{Region=cn-new-1, AccountIdEndpointMode=preferred, AccountId=111111111111, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(Region='cn-new-1', AccountIdEndpointMode='preferred', AccountId='111111111111', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.cn-new-1.amazonaws.com.cn'

def test__accountid_111111111111__region_us_gov_e():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://111111111111.ddb.us-gov-east-1.amazonaws.com'

def test__resourcearn_arn_aws_us_gov_dynamodb_us_():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://222222222222.ddb.us-gov-east-1.amazonaws.com'

def test__resourcearnlist__arn_aws_us_gov_dynamod():
    """{ResourceArnList=[arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name], Region=us-gov-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name'], Region='us-gov-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://333333333333.ddb.us-gov-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_gov_e_2():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://111111111111.ddb.us-gov-east-1.api.aws'

def test__resourcearn_arn_aws_us_gov_dynamodb_us__2():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://222222222222.ddb.us-gov-east-1.api.aws'

def test__resourcearnlist__arn_aws_us_gov_dynamod_2():
    """{ResourceArnList=[arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name], Region=us-gov-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name'], Region='us-gov-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://333333333333.ddb.us-gov-east-1.api.aws'

def test__accountid_111111111111__region_us_gov_e_3():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-gov-east-1.amazonaws.com'

def test__resourcearn_arn_aws_us_gov_dynamodb_us__3():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-gov-east-1.amazonaws.com'

def test__resourcearnlist__arn_aws_us_gov_dynamod_3():
    """{ResourceArnList=[arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name], Region=us-gov-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name'], Region='us-gov-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-gov-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_gov_e_4():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-gov-east-1.api.aws'

def test__resourcearn_arn_aws_us_gov_dynamodb_us__4():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-gov-east-1.api.aws'

def test__resourcearnlist__arn_aws_us_gov_dynamod_4():
    """{ResourceArnList=[arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name], Region=us-gov-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name'], Region='us-gov-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-gov-east-1.api.aws'

def test__accountid_111111111111__region_us_gov_e_5():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-gov-east-1.amazonaws.com'

def test__resourcearn_arn_aws_us_gov_dynamodb_us__5():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-gov-east-1.amazonaws.com'

def test__resourcearnlist__arn_aws_us_gov_dynamod_5():
    """{ResourceArnList=[arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name], Region=us-gov-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name'], Region='us-gov-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-gov-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_gov_e_6():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-gov-east-1.api.aws'

def test__resourcearn_arn_aws_us_gov_dynamodb_us__6():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-gov-east-1.api.aws'

def test__resourcearnlist__arn_aws_us_gov_dynamod_6():
    """{ResourceArnList=[arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name], Region=us-gov-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name'], Region='us-gov-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-gov-east-1.api.aws'

def test__accountid_111111111111__region_us_gov_e_7():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-gov-east-1.amazonaws.com'

def test__resourcearn_arn_aws_us_gov_dynamodb_us__7():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-gov-east-1.amazonaws.com'

def test__resourcearnlist__arn_aws_us_gov_dynamod_7():
    """{ResourceArnList=[arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name], Region=us-gov-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name'], Region='us-gov-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-gov-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_gov_e_8():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-gov-east-1.api.aws'

def test__resourcearn_arn_aws_us_gov_dynamodb_us__8():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-gov-east-1.api.aws'

def test__resourcearnlist__arn_aws_us_gov_dynamod_8():
    """{ResourceArnList=[arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name], Region=us-gov-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name'], Region='us-gov-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-gov-east-1.api.aws'

def test__accountid_111111111111__region_us_gov_e_9():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://111111111111.ddb.us-gov-east-1.amazonaws.com'

def test__resourcearn_arn_aws_us_gov_dynamodb_us__9():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://222222222222.ddb.us-gov-east-1.amazonaws.com'

def test__resourcearnlist__arn_aws_us_gov_dynamod_9():
    """{ResourceArnList=[arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name], Region=us-gov-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name'], Region='us-gov-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://333333333333.ddb.us-gov-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_gov_e_10():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://111111111111.ddb.us-gov-east-1.api.aws'

def test__resourcearn_arn_aws_us_gov_dynamodb_us__10():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://222222222222.ddb.us-gov-east-1.api.aws'

def test__resourcearnlist__arn_aws_us_gov_dynamod_10():
    """{ResourceArnList=[arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name], Region=us-gov-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name'], Region='us-gov-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://333333333333.ddb.us-gov-east-1.api.aws'

def test__accountid_111111111111__region_us_gov_e_11():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearn_arn_aws_us_gov_dynamodb_us__11():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearnlist__arn_aws_us_gov_dynamod_11():
    """{ResourceArnList=[arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name], Region=us-gov-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name'], Region='us-gov-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_gov_e_12():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearn_arn_aws_us_gov_dynamodb_us__12():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearnlist__arn_aws_us_gov_dynamod_12():
    """{ResourceArnList=[arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name], Region=us-gov-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws-us-gov:dynamodb:us-gov-east-1:333333333333:table/table_name'], Region='us-gov-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__region_us_gov_new_1__accountidendpointm():
    """{Region=us-gov-new-1, AccountIdEndpointMode=preferred, AccountId=111111111111, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(Region='us-gov-new-1', AccountIdEndpointMode='preferred', AccountId='111111111111', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-gov-new-1.amazonaws.com'

def test__accountid_111111111111__region_us_iso_e():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-iso-east-1.c2s.ic.gov'

def test__resourcearn_arn_aws_iso_dynamodb_us_iso():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-iso-east-1.c2s.ic.gov'

def test__resourcearnlist__arn_aws_iso_dynamodb_u():
    """{ResourceArnList=[arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name], Region=us-iso-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name'], Region='us-iso-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-iso-east-1.c2s.ic.gov'

def test__accountid_111111111111__region_us_iso_e_2():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-iso-east-1.api.aws.ic.gov'

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_2():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-iso-east-1.api.aws.ic.gov'

def test__resourcearnlist__arn_aws_iso_dynamodb_u_2():
    """{ResourceArnList=[arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name], Region=us-iso-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name'], Region='us-iso-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-iso-east-1.api.aws.ic.gov'

def test__accountid_111111111111__region_us_iso_e_3():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-iso-east-1.c2s.ic.gov'

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_3():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-iso-east-1.c2s.ic.gov'

def test__resourcearnlist__arn_aws_iso_dynamodb_u_3():
    """{ResourceArnList=[arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name], Region=us-iso-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name'], Region='us-iso-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-iso-east-1.c2s.ic.gov'

def test__accountid_111111111111__region_us_iso_e_4():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-iso-east-1.api.aws.ic.gov'

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_4():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-iso-east-1.api.aws.ic.gov'

def test__resourcearnlist__arn_aws_iso_dynamodb_u_4():
    """{ResourceArnList=[arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name], Region=us-iso-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name'], Region='us-iso-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-iso-east-1.api.aws.ic.gov'

def test__accountid_111111111111__region_us_iso_e_5():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-iso-east-1.c2s.ic.gov'

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_5():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-iso-east-1.c2s.ic.gov'

def test__resourcearnlist__arn_aws_iso_dynamodb_u_5():
    """{ResourceArnList=[arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name], Region=us-iso-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name'], Region='us-iso-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-iso-east-1.c2s.ic.gov'

def test__accountid_111111111111__region_us_iso_e_6():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-iso-east-1.api.aws.ic.gov'

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_6():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-iso-east-1.api.aws.ic.gov'

def test__resourcearnlist__arn_aws_iso_dynamodb_u_6():
    """{ResourceArnList=[arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name], Region=us-iso-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name'], Region='us-iso-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-iso-east-1.api.aws.ic.gov'

def test__accountid_111111111111__region_us_iso_e_7():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-iso-east-1.c2s.ic.gov'

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_7():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-iso-east-1.c2s.ic.gov'

def test__resourcearnlist__arn_aws_iso_dynamodb_u_7():
    """{ResourceArnList=[arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name], Region=us-iso-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name'], Region='us-iso-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-iso-east-1.c2s.ic.gov'

def test__accountid_111111111111__region_us_iso_e_8():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-iso-east-1.api.aws.ic.gov'

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_8():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-iso-east-1.api.aws.ic.gov'

def test__resourcearnlist__arn_aws_iso_dynamodb_u_8():
    """{ResourceArnList=[arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name], Region=us-iso-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name'], Region='us-iso-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://dynamodb-fips.us-iso-east-1.api.aws.ic.gov'

def test__accountid_111111111111__region_us_iso_e_9():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required but account endpoints are not supported in this region')):
        resolve(params)

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_9():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required but account endpoints are not supported in this region')):
        resolve(params)

def test__resourcearnlist__arn_aws_iso_dynamodb_u_9():
    """{ResourceArnList=[arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name], Region=us-iso-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name'], Region='us-iso-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required but account endpoints are not supported in this region')):
        resolve(params)

def test__accountid_111111111111__region_us_iso_e_10():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required but account endpoints are not supported in this region')):
        resolve(params)

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_10():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required but account endpoints are not supported in this region')):
        resolve(params)

def test__resourcearnlist__arn_aws_iso_dynamodb_u_10():
    """{ResourceArnList=[arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name], Region=us-iso-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name'], Region='us-iso-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required but account endpoints are not supported in this region')):
        resolve(params)

def test__accountid_111111111111__region_us_iso_e_11():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_11():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearnlist__arn_aws_iso_dynamodb_u_11():
    """{ResourceArnList=[arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name], Region=us-iso-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false}"""
    params = EndpointParams(ResourceArnList=['arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name'], Region='us-iso-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_iso_e_12():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_12():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearnlist__arn_aws_iso_dynamodb_u_12():
    """{ResourceArnList=[arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name], Region=us-iso-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true}"""
    params = EndpointParams(ResourceArnList=['arn:aws-iso:dynamodb:us-iso-east-1:333333333333:table/table_name'], Region='us-iso-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__region_us_iso_new_1__accountidendpointm():
    """{Region=us-iso-new-1, AccountIdEndpointMode=preferred, AccountId=111111111111, UseFIPS=false, UseDualStack=false}"""
    params = EndpointParams(Region='us-iso-new-1', AccountIdEndpointMode='preferred', AccountId='111111111111', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://dynamodb.us-iso-new-1.c2s.ic.gov'

def test__accountid_111111111111__region_us_east__25():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false, Endpoint=https://example.com, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False, Endpoint='https://example.com', IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://example.com'

def test__accountid_111111111111__region_us_east__26():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true, Endpoint=https://example.com, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True, Endpoint='https://example.com', IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Dualstack and custom endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_east__27():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false, Endpoint=https://example.com, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False, Endpoint='https://example.com', IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and custom endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_east__28():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true, Endpoint=https://example.com, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True, Endpoint='https://example.com', IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and custom endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_east__29():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false, Endpoint=https://example.com, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False, Endpoint='https://example.com', IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://example.com'

def test__accountid_111111111111__region_us_east__30():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true, Endpoint=https://example.com, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True, Endpoint='https://example.com', IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Dualstack and custom endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_east__31():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false, Endpoint=https://example.com, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False, Endpoint='https://example.com', IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and custom endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_east__32():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true, Endpoint=https://example.com, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True, Endpoint='https://example.com', IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and custom endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_east__33():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false, Endpoint=https://example.com, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False, Endpoint='https://example.com', IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://example.com'

def test__accountid_111111111111__region_us_east__34():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true, Endpoint=https://example.com, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True, Endpoint='https://example.com', IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Dualstack and custom endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_east__35():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false, Endpoint=https://example.com, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False, Endpoint='https://example.com', IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and custom endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_east__36():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true, Endpoint=https://example.com, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True, Endpoint='https://example.com', IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and custom endpoint are not supported')):
        resolve(params)

def test__endpoint_https___dynamodb_cn_north_1_ap_2():
    """{Endpoint=https://dynamodb.cn-north-1.api.amazonwebservices.com.cn, Region=cn-north-1, AccountIdEndpointMode=preferred, IsSearchOperation=true}"""
    params = EndpointParams(Endpoint='https://dynamodb.cn-north-1.api.amazonwebservices.com.cn', Region='cn-north-1', AccountIdEndpointMode='preferred', IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Endpoint override is not supported for dual-stack endpoints. Please enable dual-stack functionality by enabling the configuration. For more details, see: https://docs.aws.amazon.com/sdkref/latest/guide/feature-endpoints.html')):
        resolve(params)

def test__endpoint_https___dynamodb_us_gov_east_1_2():
    """{Endpoint=https://dynamodb.us-gov-east-1.api.aws, Region=us-gov-east-1, AccountIdEndpointMode=preferred, IsSearchOperation=true}"""
    params = EndpointParams(Endpoint='https://dynamodb.us-gov-east-1.api.aws', Region='us-gov-east-1', AccountIdEndpointMode='preferred', IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Endpoint override is not supported for dual-stack endpoints. Please enable dual-stack functionality by enabling the configuration. For more details, see: https://docs.aws.amazon.com/sdkref/latest/guide/feature-endpoints.html')):
        resolve(params)

def test__endpoint_https___dynamodb_us_east_1_api_3():
    """{Endpoint=https://dynamodb.us-east-1.api.aws, Region=us-east-1, AccountIdEndpointMode=preferred, IsSearchOperation=true}"""
    params = EndpointParams(Endpoint='https://dynamodb.us-east-1.api.aws', Region='us-east-1', AccountIdEndpointMode='preferred', IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Endpoint override is not supported for dual-stack endpoints. Please enable dual-stack functionality by enabling the configuration. For more details, see: https://docs.aws.amazon.com/sdkref/latest/guide/feature-endpoints.html')):
        resolve(params)

def test__endpoint_https___111111111111_ddb_us_ea_2():
    """{Endpoint=https://111111111111.ddb.us-east-1.api.aws, Region=us-east-1, AccountIdEndpointMode=preferred, IsSearchOperation=true}"""
    params = EndpointParams(Endpoint='https://111111111111.ddb.us-east-1.api.aws', Region='us-east-1', AccountIdEndpointMode='preferred', IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://111111111111.ddb.us-east-1.api.aws'

def test__endpoint_https___vpce_1a2b3c4d_5e6f_dyn_2():
    """{Endpoint=https://vpce-1a2b3c4d-5e6f.dynamodb.us-east-1.vpce.api.aws, Region=us-east-1, AccountIdEndpointMode=preferred, IsSearchOperation=true}"""
    params = EndpointParams(Endpoint='https://vpce-1a2b3c4d-5e6f.dynamodb.us-east-1.vpce.api.aws', Region='us-east-1', AccountIdEndpointMode='preferred', IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://vpce-1a2b3c4d-5e6f.dynamodb.us-east-1.vpce.api.aws'

def test__endpoint_https___dynamodb_eu_west_1_api_2():
    """{Endpoint=https://dynamodb.eu-west-1.api.aws, Region=eu-west-1, AccountIdEndpointMode=preferred, IsSearchOperation=true}"""
    params = EndpointParams(Endpoint='https://dynamodb.eu-west-1.api.aws', Region='eu-west-1', AccountIdEndpointMode='preferred', IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Endpoint override is not supported for dual-stack endpoints. Please enable dual-stack functionality by enabling the configuration. For more details, see: https://docs.aws.amazon.com/sdkref/latest/guide/feature-endpoints.html')):
        resolve(params)

def test__endpoint_https___dynamodb_us_west_2_api_2():
    """{Endpoint=https://dynamodb.us-west-2.api.aws, Region=us-west-2, AccountIdEndpointMode=preferred, IsSearchOperation=true}"""
    params = EndpointParams(Endpoint='https://dynamodb.us-west-2.api.aws', Region='us-west-2', AccountIdEndpointMode='preferred', IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Endpoint override is not supported for dual-stack endpoints. Please enable dual-stack functionality by enabling the configuration. For more details, see: https://docs.aws.amazon.com/sdkref/latest/guide/feature-endpoints.html')):
        resolve(params)

def test__endpoint_https___dynamodb_us_east_1_api_4():
    """{Endpoint=https://dynamodb.us-east-1.api.aws/, Region=us-east-1, AccountIdEndpointMode=preferred, IsSearchOperation=true}"""
    params = EndpointParams(Endpoint='https://dynamodb.us-east-1.api.aws/', Region='us-east-1', AccountIdEndpointMode='preferred', IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Endpoint override is not supported for dual-stack endpoints. Please enable dual-stack functionality by enabling the configuration. For more details, see: https://docs.aws.amazon.com/sdkref/latest/guide/feature-endpoints.html')):
        resolve(params)

def test__accountid_111111111111__region_local__a_13():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'http://localhost:8000'

def test__accountid_111111111111__region_local__a_14():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Dualstack and local endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_local__a_15():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and local endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_local__a_16():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and local endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_local__a_17():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'http://localhost:8000'

def test__accountid_111111111111__region_local__a_18():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Dualstack and local endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_local__a_19():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and local endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_local__a_20():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and local endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_local__a_21():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'http://localhost:8000'

def test__accountid_111111111111__region_local__a_22():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Dualstack and local endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_local__a_23():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and local endpoint are not supported')):
        resolve(params)

def test__accountid_111111111111__region_local__a_24():
    """{AccountId=111111111111, Region=local, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='local', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and local endpoint are not supported')):
        resolve(params)

def test__usefips_false__usedualstack_false__isse():
    """{UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Missing Region')):
        resolve(params)

def test__region_us_east_1__accountidendpointmode_5():
    """{Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false, ResourceArn=arn:aws:dynamodb:us-east-1:not_an_account:table/table_name, IsSearchOperation=true}"""
    params = EndpointParams(Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False, ResourceArn='arn:aws:dynamodb:us-east-1:not_an_account:table/table_name', IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-east-1.amazonaws.com'

def test__region_us_east_1__accountidendpointmode_6():
    """{Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_east__37():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://111111111111.search-ddb.us-east-1.amazonaws.com'

def test__accountid___region_us_east_1__accountid_4():
    """{AccountId=, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Credentials-sourced account ID parameter is invalid')):
        resolve(params)

def test__resourcearn_arn_aws_dynamodb_us_east_1__16():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://222222222222.search-ddb.us-east-1.amazonaws.com'

def test__resourcearn___region_us_east_1__account_4():
    """{ResourceArn=, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_dynamodb_af_south_1_4():
    """{ResourceArn=arn:aws:dynamodb:af-south-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:af-south-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_s3_us_east_1_222222_4():
    """{ResourceArn=arn:aws:s3:us-east-1:222222222222:stream/testStream, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws:s3:us-east-1:222222222222:stream/testStream', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_s3_af_south_1_22222_4():
    """{ResourceArn=arn:aws:s3:af-south-1:222222222222:stream/testStream, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws:s3:af-south-1:222222222222:stream/testStream', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_east__38():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://111111111111.search-ddb.us-east-1.api.aws'

def test__resourcearn_arn_aws_dynamodb_us_east_1__17():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://222222222222.search-ddb.us-east-1.api.aws'

def test__accountid_111111111111__region_us_east__39():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_dynamodb_us_east_1__18():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.us-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_east__40():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.us-east-1.api.aws'

def test__resourcearn_arn_aws_dynamodb_us_east_1__19():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.us-east-1.api.aws'

def test__region_us_east_1__accountidendpointmode_7():
    """{Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_east__41():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-east-1.amazonaws.com'

def test__accountid___region_us_east_1__accountid_5():
    """{AccountId=, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_dynamodb_us_east_1__20():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-east-1.amazonaws.com'

def test__resourcearn___region_us_east_1__account_5():
    """{ResourceArn=, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_dynamodb_af_south_1_5():
    """{ResourceArn=arn:aws:dynamodb:af-south-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:af-south-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_s3_us_east_1_222222_5():
    """{ResourceArn=arn:aws:s3:us-east-1:222222222222:stream/testStream, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws:s3:us-east-1:222222222222:stream/testStream', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_s3_af_south_1_22222_5():
    """{ResourceArn=arn:aws:s3:af-south-1:222222222222:stream/testStream, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws:s3:af-south-1:222222222222:stream/testStream', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_east__42():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-east-1.api.aws'

def test__resourcearn_arn_aws_dynamodb_us_east_1__21():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-east-1.api.aws'

def test__accountid_111111111111__region_us_east__43():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.us-east-1.amazonaws.com'

def test__resourcearn_arn_aws_dynamodb_us_east_1__22():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.us-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_east__44():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.us-east-1.api.aws'

def test__resourcearn_arn_aws_dynamodb_us_east_1__23():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.us-east-1.api.aws'

def test__region_us_east_1__accountidendpointmode_8():
    """{Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('AccountIdEndpointMode is required but no AccountID was provided or able to be loaded')):
        resolve(params)

def test__accountid_111111111111__region_us_east__45():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://111111111111.search-ddb.us-east-1.amazonaws.com'

def test__accountid___region_us_east_1__accountid_6():
    """{AccountId=, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Credentials-sourced account ID parameter is invalid')):
        resolve(params)

def test__resourcearn_arn_aws_dynamodb_us_east_1__24():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://222222222222.search-ddb.us-east-1.amazonaws.com'

def test__resourcearn___region_us_east_1__account_6():
    """{ResourceArn=, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('AccountIdEndpointMode is required but no AccountID was provided or able to be loaded')):
        resolve(params)

def test__resourcearn_arn_aws_dynamodb_af_south_1_6():
    """{ResourceArn=arn:aws:dynamodb:af-south-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:af-south-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('AccountIdEndpointMode is required but no AccountID was provided or able to be loaded')):
        resolve(params)

def test__resourcearn_arn_aws_s3_us_east_1_222222_6():
    """{ResourceArn=arn:aws:s3:us-east-1:222222222222:stream/testStream, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws:s3:us-east-1:222222222222:stream/testStream', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('AccountIdEndpointMode is required but no AccountID was provided or able to be loaded')):
        resolve(params)

def test__resourcearn_arn_aws_s3_af_south_1_22222_6():
    """{ResourceArn=arn:aws:s3:af-south-1:222222222222:stream/testStream, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws:s3:af-south-1:222222222222:stream/testStream', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('AccountIdEndpointMode is required but no AccountID was provided or able to be loaded')):
        resolve(params)

def test__accountid_111111111111__region_us_east__46():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://111111111111.search-ddb.us-east-1.api.aws'

def test__resourcearn_arn_aws_dynamodb_us_east_1__25():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://222222222222.search-ddb.us-east-1.api.aws'

def test__accountid_111111111111__region_us_east__47():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearn_arn_aws_dynamodb_us_east_1__26():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_east__48():
    """{AccountId=111111111111, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearn_arn_aws_dynamodb_us_east_1__27():
    """{ResourceArn=arn:aws:dynamodb:us-east-1:222222222222:table/table_name, Region=us-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws:dynamodb:us-east-1:222222222222:table/table_name', Region='us-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__region_us_new_1__accountidendpointmode__2():
    """{Region=us-new-1, AccountIdEndpointMode=preferred, AccountId=111111111111, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(Region='us-new-1', AccountIdEndpointMode='preferred', AccountId='111111111111', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://111111111111.search-ddb.us-new-1.amazonaws.com'

def test__accountid_111111111111__region_cn_north_13():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://111111111111.search-ddb.cn-north-1.amazonaws.com.cn'

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_13():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://222222222222.search-ddb.cn-north-1.amazonaws.com.cn'

def test__accountid_111111111111__region_cn_north_14():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://111111111111.search-ddb.cn-north-1.api.amazonwebservices.com.cn'

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_14():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://222222222222.search-ddb.cn-north-1.api.amazonwebservices.com.cn'

def test__accountid_111111111111__region_cn_north_15():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.cn-north-1.amazonaws.com.cn'

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_15():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.cn-north-1.amazonaws.com.cn'

def test__accountid_111111111111__region_cn_north_16():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.cn-north-1.api.amazonwebservices.com.cn'

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_16():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.cn-north-1.api.amazonwebservices.com.cn'

def test__accountid_111111111111__region_cn_north_17():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.cn-north-1.amazonaws.com.cn'

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_17():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.cn-north-1.amazonaws.com.cn'

def test__accountid_111111111111__region_cn_north_18():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.cn-north-1.api.amazonwebservices.com.cn'

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_18():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.cn-north-1.api.amazonwebservices.com.cn'

def test__accountid_111111111111__region_cn_north_19():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.cn-north-1.amazonaws.com.cn'

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_19():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.cn-north-1.amazonaws.com.cn'

def test__accountid_111111111111__region_cn_north_20():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.cn-north-1.api.amazonwebservices.com.cn'

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_20():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.cn-north-1.api.amazonwebservices.com.cn'

def test__accountid_111111111111__region_cn_north_21():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://111111111111.search-ddb.cn-north-1.amazonaws.com.cn'

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_21():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://222222222222.search-ddb.cn-north-1.amazonaws.com.cn'

def test__accountid_111111111111__region_cn_north_22():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://111111111111.search-ddb.cn-north-1.api.amazonwebservices.com.cn'

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_22():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://222222222222.search-ddb.cn-north-1.api.amazonwebservices.com.cn'

def test__accountid_111111111111__region_cn_north_23():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_23():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__accountid_111111111111__region_cn_north_24():
    """{AccountId=111111111111, Region=cn-north-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='cn-north-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearn_arn_aws_cn_dynamodb_cn_nort_24():
    """{ResourceArn=arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name, Region=cn-north-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-cn:dynamodb:cn-north-1:222222222222:table/table_name', Region='cn-north-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__region_cn_new_1__accountidendpointmode__2():
    """{Region=cn-new-1, AccountIdEndpointMode=preferred, AccountId=111111111111, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(Region='cn-new-1', AccountIdEndpointMode='preferred', AccountId='111111111111', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.cn-new-1.amazonaws.com.cn'

def test__accountid_111111111111__region_us_gov_e_13():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://111111111111.search-ddb.us-gov-east-1.amazonaws.com'

def test__resourcearn_arn_aws_us_gov_dynamodb_us__13():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://222222222222.search-ddb.us-gov-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_gov_e_14():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://111111111111.search-ddb.us-gov-east-1.api.aws'

def test__resourcearn_arn_aws_us_gov_dynamodb_us__14():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://222222222222.search-ddb.us-gov-east-1.api.aws'

def test__accountid_111111111111__region_us_gov_e_15():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-gov-east-1.amazonaws.com'

def test__resourcearn_arn_aws_us_gov_dynamodb_us__15():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-gov-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_gov_e_16():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.us-gov-east-1.api.aws'

def test__resourcearn_arn_aws_us_gov_dynamodb_us__16():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.us-gov-east-1.api.aws'

def test__accountid_111111111111__region_us_gov_e_17():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-gov-east-1.amazonaws.com'

def test__resourcearn_arn_aws_us_gov_dynamodb_us__17():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-gov-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_gov_e_18():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-gov-east-1.api.aws'

def test__resourcearn_arn_aws_us_gov_dynamodb_us__18():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-gov-east-1.api.aws'

def test__accountid_111111111111__region_us_gov_e_19():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-gov-east-1.amazonaws.com'

def test__resourcearn_arn_aws_us_gov_dynamodb_us__19():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-gov-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_gov_e_20():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.us-gov-east-1.api.aws'

def test__resourcearn_arn_aws_us_gov_dynamodb_us__20():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.us-gov-east-1.api.aws'

def test__accountid_111111111111__region_us_gov_e_21():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://111111111111.search-ddb.us-gov-east-1.amazonaws.com'

def test__resourcearn_arn_aws_us_gov_dynamodb_us__21():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://222222222222.search-ddb.us-gov-east-1.amazonaws.com'

def test__accountid_111111111111__region_us_gov_e_22():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://111111111111.search-ddb.us-gov-east-1.api.aws'

def test__resourcearn_arn_aws_us_gov_dynamodb_us__22():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://222222222222.search-ddb.us-gov-east-1.api.aws'

def test__accountid_111111111111__region_us_gov_e_23():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearn_arn_aws_us_gov_dynamodb_us__23():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_gov_e_24():
    """{AccountId=111111111111, Region=us-gov-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-gov-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearn_arn_aws_us_gov_dynamodb_us__24():
    """{ResourceArn=arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name, Region=us-gov-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-us-gov:dynamodb:us-gov-east-1:222222222222:table/table_name', Region='us-gov-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__region_us_gov_new_1__accountidendpointm_2():
    """{Region=us-gov-new-1, AccountIdEndpointMode=preferred, AccountId=111111111111, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(Region='us-gov-new-1', AccountIdEndpointMode='preferred', AccountId='111111111111', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-gov-new-1.amazonaws.com'

def test__accountid_111111111111__region_us_iso_e_13():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-iso-east-1.c2s.ic.gov'

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_13():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-iso-east-1.c2s.ic.gov'

def test__accountid_111111111111__region_us_iso_e_14():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-iso-east-1.api.aws.ic.gov'

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_14():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=preferred, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='preferred', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-iso-east-1.api.aws.ic.gov'

def test__accountid_111111111111__region_us_iso_e_15():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.us-iso-east-1.c2s.ic.gov'

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_15():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.us-iso-east-1.c2s.ic.gov'

def test__accountid_111111111111__region_us_iso_e_16():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.us-iso-east-1.api.aws.ic.gov'

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_16():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=preferred, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='preferred', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.us-iso-east-1.api.aws.ic.gov'

def test__accountid_111111111111__region_us_iso_e_17():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-iso-east-1.c2s.ic.gov'

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_17():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-iso-east-1.c2s.ic.gov'

def test__accountid_111111111111__region_us_iso_e_18():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-iso-east-1.api.aws.ic.gov'

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_18():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=disabled, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='disabled', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-iso-east-1.api.aws.ic.gov'

def test__accountid_111111111111__region_us_iso_e_19():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.us-iso-east-1.c2s.ic.gov'

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_19():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.us-iso-east-1.c2s.ic.gov'

def test__accountid_111111111111__region_us_iso_e_20():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.us-iso-east-1.api.aws.ic.gov'

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_20():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=disabled, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='disabled', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb-fips.us-iso-east-1.api.aws.ic.gov'

def test__accountid_111111111111__region_us_iso_e_21():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required but account endpoints are not supported in this region')):
        resolve(params)

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_21():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required but account endpoints are not supported in this region')):
        resolve(params)

def test__accountid_111111111111__region_us_iso_e_22():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required but account endpoints are not supported in this region')):
        resolve(params)

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_22():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=required, UseFIPS=false, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='required', UseFIPS=False, UseDualStack=True, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required but account endpoints are not supported in this region')):
        resolve(params)

def test__accountid_111111111111__region_us_iso_e_23():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_23():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=False, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__accountid_111111111111__region_us_iso_e_24():
    """{AccountId=111111111111, Region=us-iso-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(AccountId='111111111111', Region='us-iso-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__resourcearn_arn_aws_iso_dynamodb_us_iso_24():
    """{ResourceArn=arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name, Region=us-iso-east-1, AccountIdEndpointMode=required, UseFIPS=true, UseDualStack=true, IsSearchOperation=true}"""
    params = EndpointParams(ResourceArn='arn:aws-iso:dynamodb:us-iso-east-1:222222222222:table/table_name', Region='us-iso-east-1', AccountIdEndpointMode='required', UseFIPS=True, UseDualStack=True, IsSearchOperation=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: AccountIdEndpointMode is required and FIPS is enabled, but FIPS account endpoints are not supported')):
        resolve(params)

def test__region_us_iso_new_1__accountidendpointm_2():
    """{Region=us-iso-new-1, AccountIdEndpointMode=preferred, AccountId=111111111111, UseFIPS=false, UseDualStack=false, IsSearchOperation=true}"""
    params = EndpointParams(Region='us-iso-new-1', AccountIdEndpointMode='preferred', AccountId='111111111111', UseFIPS=False, UseDualStack=False, IsSearchOperation=True)
    result = resolve(params)
    assert result.url == 'https://search-dynamodb.us-iso-new-1.c2s.ic.gov'