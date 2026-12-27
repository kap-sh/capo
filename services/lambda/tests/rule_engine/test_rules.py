import pytest
from capo_lambda._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_lambda._rule_engine._endpoint_runtime import EndpointError
import re
import zapros

def test_for_region_af_south_1_with_fips_disabled():
    """For region af-south-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='af-south-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.af-south-1.amazonaws.com'

def test_for_region_af_south_1_with_fips_disabled_2():
    """For region af-south-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='af-south-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.af-south-1.api.aws'

def test_for_region_ap_east_1_with_fips_disabled_():
    """For region ap-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='ap-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.ap-east-1.amazonaws.com'

def test_for_region_ap_east_1_with_fips_disabled__2():
    """For region ap-east-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='ap-east-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.ap-east-1.api.aws'

def test_for_region_ap_northeast_1_with_fips_disa():
    """For region ap-northeast-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='ap-northeast-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.ap-northeast-1.amazonaws.com'

def test_for_region_ap_northeast_1_with_fips_disa_2():
    """For region ap-northeast-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='ap-northeast-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.ap-northeast-1.api.aws'

def test_for_region_ap_northeast_2_with_fips_disa():
    """For region ap-northeast-2 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='ap-northeast-2', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.ap-northeast-2.amazonaws.com'

def test_for_region_ap_northeast_2_with_fips_disa_2():
    """For region ap-northeast-2 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='ap-northeast-2', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.ap-northeast-2.api.aws'

def test_for_region_ap_northeast_3_with_fips_disa():
    """For region ap-northeast-3 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='ap-northeast-3', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.ap-northeast-3.amazonaws.com'

def test_for_region_ap_northeast_3_with_fips_disa_2():
    """For region ap-northeast-3 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='ap-northeast-3', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.ap-northeast-3.api.aws'

def test_for_region_ap_south_1_with_fips_disabled():
    """For region ap-south-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='ap-south-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.ap-south-1.amazonaws.com'

def test_for_region_ap_south_1_with_fips_disabled_2():
    """For region ap-south-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='ap-south-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.ap-south-1.api.aws'

def test_for_region_ap_southeast_1_with_fips_disa():
    """For region ap-southeast-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='ap-southeast-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.ap-southeast-1.amazonaws.com'

def test_for_region_ap_southeast_1_with_fips_disa_2():
    """For region ap-southeast-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='ap-southeast-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.ap-southeast-1.api.aws'

def test_for_region_ap_southeast_2_with_fips_disa():
    """For region ap-southeast-2 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='ap-southeast-2', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.ap-southeast-2.amazonaws.com'

def test_for_region_ap_southeast_2_with_fips_disa_2():
    """For region ap-southeast-2 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='ap-southeast-2', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.ap-southeast-2.api.aws'

def test_for_region_ap_southeast_3_with_fips_disa():
    """For region ap-southeast-3 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='ap-southeast-3', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.ap-southeast-3.amazonaws.com'

def test_for_region_ap_southeast_3_with_fips_disa_2():
    """For region ap-southeast-3 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='ap-southeast-3', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.ap-southeast-3.api.aws'

def test_for_region_ca_central_1_with_fips_disabl():
    """For region ca-central-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='ca-central-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.ca-central-1.amazonaws.com'

def test_for_region_ca_central_1_with_fips_disabl_2():
    """For region ca-central-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='ca-central-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.ca-central-1.api.aws'

def test_for_region_eu_central_1_with_fips_disabl():
    """For region eu-central-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='eu-central-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.eu-central-1.amazonaws.com'

def test_for_region_eu_central_1_with_fips_disabl_2():
    """For region eu-central-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='eu-central-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.eu-central-1.api.aws'

def test_for_region_eu_north_1_with_fips_disabled():
    """For region eu-north-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='eu-north-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.eu-north-1.amazonaws.com'

def test_for_region_eu_north_1_with_fips_disabled_2():
    """For region eu-north-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='eu-north-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.eu-north-1.api.aws'

def test_for_region_eu_south_1_with_fips_disabled():
    """For region eu-south-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='eu-south-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.eu-south-1.amazonaws.com'

def test_for_region_eu_south_1_with_fips_disabled_2():
    """For region eu-south-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='eu-south-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.eu-south-1.api.aws'

def test_for_region_eu_west_1_with_fips_disabled_():
    """For region eu-west-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='eu-west-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.eu-west-1.amazonaws.com'

def test_for_region_eu_west_1_with_fips_disabled__2():
    """For region eu-west-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='eu-west-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.eu-west-1.api.aws'

def test_for_region_eu_west_2_with_fips_disabled_():
    """For region eu-west-2 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='eu-west-2', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.eu-west-2.amazonaws.com'

def test_for_region_eu_west_2_with_fips_disabled__2():
    """For region eu-west-2 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='eu-west-2', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.eu-west-2.api.aws'

def test_for_region_eu_west_3_with_fips_disabled_():
    """For region eu-west-3 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='eu-west-3', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.eu-west-3.amazonaws.com'

def test_for_region_eu_west_3_with_fips_disabled__2():
    """For region eu-west-3 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='eu-west-3', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.eu-west-3.api.aws'

def test_for_region_me_south_1_with_fips_disabled():
    """For region me-south-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='me-south-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.me-south-1.amazonaws.com'

def test_for_region_me_south_1_with_fips_disabled_2():
    """For region me-south-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='me-south-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.me-south-1.api.aws'

def test_for_region_sa_east_1_with_fips_disabled_():
    """For region sa-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='sa-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.sa-east-1.amazonaws.com'

def test_for_region_sa_east_1_with_fips_disabled__2():
    """For region sa-east-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='sa-east-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.sa-east-1.api.aws'

def test_for_region_us_east_1_with_fips_disabled_():
    """For region us-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.us-east-1.amazonaws.com'

def test_for_region_us_east_1_with_fips_enabled_a():
    """For region us-east-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda-fips.us-east-1.amazonaws.com'

def test_for_region_us_east_1_with_fips_disabled__2():
    """For region us-east-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.us-east-1.api.aws'

def test_for_region_us_east_2_with_fips_disabled_():
    """For region us-east-2 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-east-2', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.us-east-2.amazonaws.com'

def test_for_region_us_east_2_with_fips_enabled_a():
    """For region us-east-2 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-east-2', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda-fips.us-east-2.amazonaws.com'

def test_for_region_us_east_2_with_fips_disabled__2():
    """For region us-east-2 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='us-east-2', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.us-east-2.api.aws'

def test_for_region_us_west_1_with_fips_disabled_():
    """For region us-west-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-west-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.us-west-1.amazonaws.com'

def test_for_region_us_west_1_with_fips_enabled_a():
    """For region us-west-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-west-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda-fips.us-west-1.amazonaws.com'

def test_for_region_us_west_1_with_fips_disabled__2():
    """For region us-west-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='us-west-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.us-west-1.api.aws'

def test_for_region_us_west_2_with_fips_disabled_():
    """For region us-west-2 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-west-2', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.us-west-2.amazonaws.com'

def test_for_region_us_west_2_with_fips_enabled_a():
    """For region us-west-2 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-west-2', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda-fips.us-west-2.amazonaws.com'

def test_for_region_us_west_2_with_fips_disabled__2():
    """For region us-west-2 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='us-west-2', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.us-west-2.api.aws'

def test_for_region_us_east_1_with_fips_enabled_a_2():
    """For region us-east-1 with FIPS enabled and DualStack enabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda-fips.us-east-1.api.aws'

def test_for_region_cn_north_1_with_fips_disabled():
    """For region cn-north-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='cn-north-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.cn-north-1.amazonaws.com.cn'

def test_for_region_cn_north_1_with_fips_disabled_2():
    """For region cn-north-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='cn-north-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.cn-north-1.api.amazonwebservices.com.cn'

def test_for_region_cn_northwest_1_with_fips_disa():
    """For region cn-northwest-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='cn-northwest-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.cn-northwest-1.amazonaws.com.cn'

def test_for_region_cn_northwest_1_with_fips_disa_2():
    """For region cn-northwest-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='cn-northwest-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.cn-northwest-1.api.amazonwebservices.com.cn'

def test_for_region_cn_north_1_with_fips_enabled_():
    """For region cn-north-1 with FIPS enabled and DualStack enabled"""
    params = EndpointParams(Region='cn-north-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda-fips.cn-north-1.api.amazonwebservices.com.cn'

def test_for_region_cn_north_1_with_fips_enabled__2():
    """For region cn-north-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='cn-north-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda-fips.cn-north-1.amazonaws.com.cn'

def test_for_region_us_gov_east_1_with_fips_disab():
    """For region us-gov-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-gov-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.us-gov-east-1.amazonaws.com'

def test_for_region_us_gov_east_1_with_fips_enabl():
    """For region us-gov-east-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-gov-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda-fips.us-gov-east-1.amazonaws.com'

def test_for_region_us_gov_west_1_with_fips_disab():
    """For region us-gov-west-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-gov-west-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.us-gov-west-1.amazonaws.com'

def test_for_region_us_gov_west_1_with_fips_enabl():
    """For region us-gov-west-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-gov-west-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda-fips.us-gov-west-1.amazonaws.com'

def test_for_region_us_gov_east_1_with_fips_enabl_2():
    """For region us-gov-east-1 with FIPS enabled and DualStack enabled"""
    params = EndpointParams(Region='us-gov-east-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda-fips.us-gov-east-1.api.aws'

def test_for_region_us_gov_east_1_with_fips_disab_2():
    """For region us-gov-east-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='us-gov-east-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://lambda.us-gov-east-1.api.aws'

def test_for_region_us_iso_east_1_with_fips_disab():
    """For region us-iso-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-iso-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.us-iso-east-1.c2s.ic.gov'

def test_for_region_us_iso_west_1_with_fips_disab():
    """For region us-iso-west-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-iso-west-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.us-iso-west-1.c2s.ic.gov'

def test_for_region_us_iso_east_1_with_fips_enabl():
    """For region us-iso-east-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-iso-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda-fips.us-iso-east-1.c2s.ic.gov'

def test_for_region_us_isob_east_1_with_fips_disa():
    """For region us-isob-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-isob-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda.us-isob-east-1.sc2s.sgov.gov'

def test_for_region_us_isob_east_1_with_fips_enab():
    """For region us-isob-east-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-isob-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://lambda-fips.us-isob-east-1.sc2s.sgov.gov'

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