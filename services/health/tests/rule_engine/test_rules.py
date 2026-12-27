import pytest
from capo_health._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_health._rule_engine._endpoint_runtime import EndpointError
import re
import zapros

def test_for_region_aws_global_with_fips_disabled():
    """For region aws-global with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='aws-global', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://global.health.amazonaws.com'

def test_for_region_us_east_1_with_fips_enabled_a():
    """For region us-east-1 with FIPS enabled and DualStack enabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health-fips.us-east-1.api.aws'

def test_for_region_us_east_1_with_fips_enabled_a_2():
    """For region us-east-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health-fips.us-east-1.amazonaws.com'

def test_for_region_us_east_1_with_fips_disabled_():
    """For region us-east-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health.us-east-1.api.aws'

def test_for_region_us_east_1_with_fips_disabled__2():
    """For region us-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health.us-east-1.amazonaws.com'

def test_for_region_aws_cn_global_with_fips_disab():
    """For region aws-cn-global with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='aws-cn-global', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://global.health.amazonaws.com.cn'

def test_for_region_cn_north_1_with_fips_enabled_():
    """For region cn-north-1 with FIPS enabled and DualStack enabled"""
    params = EndpointParams(Region='cn-north-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health-fips.cn-north-1.api.amazonwebservices.com.cn'

def test_for_region_cn_north_1_with_fips_enabled__2():
    """For region cn-north-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='cn-north-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health-fips.cn-north-1.amazonaws.com.cn'

def test_for_region_cn_north_1_with_fips_disabled():
    """For region cn-north-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='cn-north-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health.cn-north-1.api.amazonwebservices.com.cn'

def test_for_region_cn_north_1_with_fips_disabled_2():
    """For region cn-north-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='cn-north-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health.cn-north-1.amazonaws.com.cn'

def test_for_region_us_gov_east_1_with_fips_enabl():
    """For region us-gov-east-1 with FIPS enabled and DualStack enabled"""
    params = EndpointParams(Region='us-gov-east-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health-fips.us-gov-east-1.api.aws'

def test_for_region_us_gov_east_1_with_fips_enabl_2():
    """For region us-gov-east-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-gov-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health-fips.us-gov-east-1.amazonaws.com'

def test_for_region_us_gov_east_1_with_fips_disab():
    """For region us-gov-east-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='us-gov-east-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health.us-gov-east-1.api.aws'

def test_for_region_us_gov_east_1_with_fips_disab_2():
    """For region us-gov-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-gov-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health.us-gov-east-1.amazonaws.com'

def test_for_region_us_iso_east_1_with_fips_disab():
    """For region us-iso-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-iso-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health.us-iso-east-1.c2s.ic.gov'

def test_for_region_us_iso_east_1_with_fips_enabl():
    """For region us-iso-east-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-iso-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health-fips.us-iso-east-1.c2s.ic.gov'

def test_for_region_us_isob_east_1_with_fips_disa():
    """For region us-isob-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-isob-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health.us-isob-east-1.sc2s.sgov.gov'

def test_for_region_us_isob_east_1_with_fips_enab():
    """For region us-isob-east-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-isob-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health-fips.us-isob-east-1.sc2s.sgov.gov'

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

def test_for_region_us_east_1_with_fips_disabled__3():
    """For region us-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health.us-east-1.amazonaws.com'

def test_for_region_us_east_1_with_fips_disabled__4():
    """For region us-east-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health.us-east-1.api.aws'

def test_for_region_us_east_1_with_fips_enabled_a_3():
    """For region us-east-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health-fips.us-east-1.amazonaws.com'

def test_for_region_us_east_1_with_fips_enabled_a_4():
    """For region us-east-1 with FIPS enabled and DualStack enabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health-fips.us-east-1.api.aws'

def test_for_region_aws_global_with_fips_disabled_2():
    """For region aws-global with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='aws-global', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://global.health.amazonaws.com'

def test_for_region_cn_north_1_with_fips_disabled_3():
    """For region cn-north-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='cn-north-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health.cn-north-1.amazonaws.com.cn'

def test_for_region_cn_north_1_with_fips_disabled_4():
    """For region cn-north-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='cn-north-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health.cn-north-1.api.amazonwebservices.com.cn'

def test_for_region_cn_north_1_with_fips_enabled__3():
    """For region cn-north-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='cn-north-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health-fips.cn-north-1.amazonaws.com.cn'

def test_for_region_cn_north_1_with_fips_enabled__4():
    """For region cn-north-1 with FIPS enabled and DualStack enabled"""
    params = EndpointParams(Region='cn-north-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health-fips.cn-north-1.api.amazonwebservices.com.cn'

def test_for_region_aws_cn_global_with_fips_disab_2():
    """For region aws-cn-global with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='aws-cn-global', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://global.health.amazonaws.com.cn'

def test_for_region_us_gov_east_1_with_fips_disab_3():
    """For region us-gov-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-gov-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health.us-gov-east-1.amazonaws.com'

def test_for_region_us_gov_east_1_with_fips_disab_4():
    """For region us-gov-east-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='us-gov-east-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health.us-gov-east-1.api.aws'

def test_for_region_us_gov_east_1_with_fips_enabl_3():
    """For region us-gov-east-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-gov-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health-fips.us-gov-east-1.amazonaws.com'

def test_for_region_us_gov_east_1_with_fips_enabl_4():
    """For region us-gov-east-1 with FIPS enabled and DualStack enabled"""
    params = EndpointParams(Region='us-gov-east-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health-fips.us-gov-east-1.api.aws'

def test_for_region_us_iso_east_1_with_fips_disab_2():
    """For region us-iso-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-iso-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health.us-iso-east-1.c2s.ic.gov'

def test_for_region_us_iso_east_1_with_fips_enabl_2():
    """For region us-iso-east-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-iso-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health-fips.us-iso-east-1.c2s.ic.gov'

def test_for_region_us_isob_east_1_with_fips_disa_2():
    """For region us-isob-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-isob-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health.us-isob-east-1.sc2s.sgov.gov'

def test_for_region_us_iso_east_1_with_fips_disab_3():
    """For region us-iso-east-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='us-iso-east-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health.us-iso-east-1.api.aws.ic.gov'

def test_for_region_us_iso_east_1_with_fips_enabl_3():
    """For region us-iso-east-1 with FIPS enabled and DualStack enabled"""
    params = EndpointParams(Region='us-iso-east-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health-fips.us-iso-east-1.api.aws.ic.gov'

def test_for_region_us_isob_east_1_with_fips_enab_2():
    """For region us-isob-east-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-isob-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health-fips.us-isob-east-1.sc2s.sgov.gov'

def test_for_region_us_isob_east_1_with_fips_disa_3():
    """For region us-isob-east-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='us-isob-east-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health.us-isob-east-1.api.aws.scloud'

def test_for_region_us_isob_east_1_with_fips_enab_3():
    """For region us-isob-east-1 with FIPS enabled and DualStack enabled"""
    params = EndpointParams(Region='us-isob-east-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health-fips.us-isob-east-1.api.aws.scloud'

def test_for_region_us_isof_south_1_with_fips_dis():
    """For region us-isof-south-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-isof-south-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health.us-isof-south-1.csp.hci.ic.gov'

def test_for_region_us_isof_south_1_with_fips_dis_2():
    """For region us-isof-south-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='us-isof-south-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health.us-isof-south-1.api.aws.hci.ic.gov'

def test_for_region_us_isof_south_1_with_fips_ena():
    """For region us-isof-south-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-isof-south-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health-fips.us-isof-south-1.csp.hci.ic.gov'

def test_for_region_us_isof_south_1_with_fips_ena_2():
    """For region us-isof-south-1 with FIPS enabled and DualStack enabled"""
    params = EndpointParams(Region='us-isof-south-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health-fips.us-isof-south-1.api.aws.hci.ic.gov'

def test_for_region_eu_isoe_west_1_with_fips_disa():
    """For region eu-isoe-west-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='eu-isoe-west-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health.eu-isoe-west-1.cloud.adc-e.uk'

def test_for_region_eu_isoe_west_1_with_fips_disa_2():
    """For region eu-isoe-west-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='eu-isoe-west-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health.eu-isoe-west-1.api.cloud-aws.adc-e.uk'

def test_for_region_eu_isoe_west_1_with_fips_enab():
    """For region eu-isoe-west-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='eu-isoe-west-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health-fips.eu-isoe-west-1.cloud.adc-e.uk'

def test_for_region_eu_isoe_west_1_with_fips_enab_2():
    """For region eu-isoe-west-1 with FIPS enabled and DualStack enabled"""
    params = EndpointParams(Region='eu-isoe-west-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health-fips.eu-isoe-west-1.api.cloud-aws.adc-e.uk'

def test_for_region_eusc_de_east_1_with_fips_disa():
    """For region eusc-de-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='eusc-de-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health.eusc-de-east-1.api.amazonwebservices.eu'

def test_for_region_eusc_de_east_1_with_fips_disa_2():
    """For region eusc-de-east-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='eusc-de-east-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health.eusc-de-east-1.api.amazonwebservices.eu'

def test_for_region_eusc_de_east_1_with_fips_enab():
    """For region eusc-de-east-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='eusc-de-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://health-fips.eusc-de-east-1.api.amazonwebservices.eu'

def test_for_region_eusc_de_east_1_with_fips_enab_2():
    """For region eusc-de-east-1 with FIPS enabled and DualStack enabled"""
    params = EndpointParams(Region='eusc-de-east-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://health-fips.eusc-de-east-1.api.amazonwebservices.eu'

def test_for_custom_endpoint_with_region_set_and__2():
    """For custom endpoint with region set and fips disabled and dualstack disabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False, Endpoint='https://example.com')
    result = resolve(params)
    assert result.url == 'https://example.com'

def test_for_custom_endpoint_with_region_not_set__2():
    """For custom endpoint with region not set and fips disabled and dualstack disabled"""
    params = EndpointParams(UseFIPS=False, UseDualStack=False, Endpoint='https://example.com')
    result = resolve(params)
    assert result.url == 'https://example.com'

def test_missing_region_2():
    """Missing region"""
    params = EndpointParams()
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Missing Region')):
        resolve(params)

def test_for_custom_endpoint_with_fips_enabled_an_2():
    """For custom endpoint with fips enabled and dualstack disabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=True, UseDualStack=False, Endpoint='https://example.com')
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and custom endpoint are not supported')):
        resolve(params)

def test_for_custom_endpoint_with_fips_disabled_a_2():
    """For custom endpoint with fips disabled and dualstack enabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=True, Endpoint='https://example.com')
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Dualstack and custom endpoint are not supported')):
        resolve(params)