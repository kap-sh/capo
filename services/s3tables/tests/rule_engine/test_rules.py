import pytest
from capo_s3tables._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_s3tables._rule_engine._endpoint_runtime import EndpointError
import re
import zapros

def test_for_custom_endpoint_with_region_not_set_():
    """For custom endpoint with region not set and fips disabled"""
    params = EndpointParams(Endpoint='https://example.com', UseFIPS=False)
    result = resolve(params)
    assert result.url == 'https://example.com'

def test_for_custom_endpoint_with_fips_enabled():
    """For custom endpoint with fips enabled"""
    params = EndpointParams(Endpoint='https://example.com', UseFIPS=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: FIPS and custom endpoint are not supported')):
        resolve(params)

def test_for_custom_endpoint_with_fips_disabled_a():
    """For custom endpoint with fips disabled and dualstack enabled"""
    params = EndpointParams(Endpoint='https://example.com', UseFIPS=False, UseDualStack=True)
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Dualstack and custom endpoint are not supported')):
        resolve(params)

def test_for_region_us_east_1_with_fips_enabled_a():
    """For region us-east-1 with FIPS enabled and DualStack enabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://s3tables-fips.us-east-1.api.aws'

def test_for_region_us_east_1_with_fips_enabled_a_2():
    """For region us-east-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://s3tables-fips.us-east-1.amazonaws.com'

def test_for_region_us_east_1_with_fips_disabled_():
    """For region us-east-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://s3tables.us-east-1.api.aws'

def test_for_region_us_east_1_with_fips_disabled__2():
    """For region us-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://s3tables.us-east-1.amazonaws.com'

def test_for_region_cn_northwest_1_with_fips_enab():
    """For region cn-northwest-1 with FIPS enabled and DualStack enabled"""
    params = EndpointParams(Region='cn-northwest-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://s3tables-fips.cn-northwest-1.api.amazonwebservices.com.cn'

def test_for_region_cn_northwest_1_with_fips_enab_2():
    """For region cn-northwest-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='cn-northwest-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://s3tables-fips.cn-northwest-1.amazonaws.com.cn'

def test_for_region_cn_northwest_1_with_fips_disa():
    """For region cn-northwest-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='cn-northwest-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://s3tables.cn-northwest-1.api.amazonwebservices.com.cn'

def test_for_region_cn_northwest_1_with_fips_disa_2():
    """For region cn-northwest-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='cn-northwest-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://s3tables.cn-northwest-1.amazonaws.com.cn'

def test_for_region_eusc_de_east_1_with_fips_enab():
    """For region eusc-de-east-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='eusc-de-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://s3tables-fips.eusc-de-east-1.amazonaws.eu'

def test_for_region_eusc_de_east_1_with_fips_disa():
    """For region eusc-de-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='eusc-de-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://s3tables.eusc-de-east-1.amazonaws.eu'

def test_for_region_us_iso_east_1_with_fips_enabl():
    """For region us-iso-east-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-iso-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://s3tables-fips.us-iso-east-1.c2s.ic.gov'

def test_for_region_us_iso_east_1_with_fips_disab():
    """For region us-iso-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-iso-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://s3tables.us-iso-east-1.c2s.ic.gov'

def test_for_region_us_isob_east_1_with_fips_enab():
    """For region us-isob-east-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-isob-east-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://s3tables-fips.us-isob-east-1.sc2s.sgov.gov'

def test_for_region_us_isob_east_1_with_fips_disa():
    """For region us-isob-east-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-isob-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://s3tables.us-isob-east-1.sc2s.sgov.gov'

def test_for_region_eu_isoe_west_1_with_fips_enab():
    """For region eu-isoe-west-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='eu-isoe-west-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://s3tables-fips.eu-isoe-west-1.cloud.adc-e.uk'

def test_for_region_eu_isoe_west_1_with_fips_disa():
    """For region eu-isoe-west-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='eu-isoe-west-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://s3tables.eu-isoe-west-1.cloud.adc-e.uk'

def test_for_region_us_isof_south_1_with_fips_ena():
    """For region us-isof-south-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-isof-south-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://s3tables-fips.us-isof-south-1.csp.hci.ic.gov'

def test_for_region_us_isof_south_1_with_fips_dis():
    """For region us-isof-south-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-isof-south-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://s3tables.us-isof-south-1.csp.hci.ic.gov'

def test_for_region_us_gov_west_1_with_fips_enabl():
    """For region us-gov-west-1 with FIPS enabled and DualStack enabled"""
    params = EndpointParams(Region='us-gov-west-1', UseFIPS=True, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://s3tables-fips.us-gov-west-1.api.aws'

def test_for_region_us_gov_west_1_with_fips_enabl_2():
    """For region us-gov-west-1 with FIPS enabled and DualStack disabled"""
    params = EndpointParams(Region='us-gov-west-1', UseFIPS=True, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://s3tables-fips.us-gov-west-1.amazonaws.com'

def test_for_region_us_gov_west_1_with_fips_disab():
    """For region us-gov-west-1 with FIPS disabled and DualStack enabled"""
    params = EndpointParams(Region='us-gov-west-1', UseFIPS=False, UseDualStack=True)
    result = resolve(params)
    assert result.url == 'https://s3tables.us-gov-west-1.api.aws'

def test_for_region_us_gov_west_1_with_fips_disab_2():
    """For region us-gov-west-1 with FIPS disabled and DualStack disabled"""
    params = EndpointParams(Region='us-gov-west-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://s3tables.us-gov-west-1.amazonaws.com'

def test_missing_region():
    """Missing region"""
    params = EndpointParams()
    with pytest.raises(EndpointError, match=re.escape('Invalid Configuration: Missing Region')):
        resolve(params)

def test_a_data_plane_operation_in_us_east_1_take():
    """A data-plane operation in us-east-1 takes the account label from the addressed ARN"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False, IsPutRowsEndpoint=True, TableResourceArn='arn:aws:s3tables:us-east-1:111122223333:bucket/example-bucket/table/example-table')
    result = resolve(params)
    assert result.url == 'https://111122223333.putrows.s3tables-data.us-east-1.api.aws'

def test_the_data_plane_namespace_is_dual_stack_o():
    """The data-plane namespace is dual-stack only, so UseDualStack=true resolves identically"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=True, IsPutRowsEndpoint=True, TableResourceArn='arn:aws:s3tables:us-east-1:111122223333:bucket/example-bucket/table/example-table')
    result = resolve(params)
    assert result.url == 'https://111122223333.putrows.s3tables-data.us-east-1.api.aws'

def test_putrows_data_plane_operation_in_the_aws_():
    """PutRows data-plane operation in the aws-cn partition"""
    params = EndpointParams(Region='cn-north-1', UseFIPS=False, UseDualStack=False, IsPutRowsEndpoint=True, TableResourceArn='arn:aws-cn:s3tables:cn-north-1:111122223333:bucket/example-bucket/table/example-table')
    result = resolve(params)
    assert result.url == 'https://111122223333.putrows.s3tables-data.cn-north-1.api.amazonwebservices.com.cn'

def test_putrows_data_plane_operation_in_the_aws__2():
    """PutRows data-plane operation in the aws-us-gov partition (non-FIPS)"""
    params = EndpointParams(Region='us-gov-west-1', UseFIPS=False, UseDualStack=False, IsPutRowsEndpoint=True, TableResourceArn='arn:aws-us-gov:s3tables:us-gov-west-1:111122223333:bucket/example-bucket')
    result = resolve(params)
    assert result.url == 'https://111122223333.putrows.s3tables-data.us-gov-west-1.api.aws'

def test_putrows_data_plane_operation_with_fips_r():
    """PutRows data-plane operation with FIPS resolves to the -fips host (aws-us-gov)"""
    params = EndpointParams(Region='us-gov-west-1', UseFIPS=True, UseDualStack=False, IsPutRowsEndpoint=True, TableResourceArn='arn:aws-us-gov:s3tables:us-gov-west-1:111122223333:bucket/example-bucket')
    result = resolve(params)
    assert result.url == 'https://111122223333.putrows.s3tables-data-fips.us-gov-west-1.api.aws'

def test_putrows_data_plane_operation_with_fips_r_2():
    """PutRows data-plane operation with FIPS resolves to the -fips host (commercial aws)"""
    params = EndpointParams(Region='us-east-1', UseFIPS=True, UseDualStack=False, IsPutRowsEndpoint=True, TableResourceArn='arn:aws:s3tables:us-east-1:111122223333:bucket/example-bucket/table/example-table')
    result = resolve(params)
    assert result.url == 'https://111122223333.putrows.s3tables-data-fips.us-east-1.api.aws'

def test_with_no_arn_in_the_request_there_is_no_a():
    """With no ARN in the request there is no account label, so resolution fails"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False, IsPutRowsEndpoint=True)
    with pytest.raises(EndpointError, match=re.escape('The S3 Tables PutRows data-plane endpoint requires an s3tables ARN with a valid account ID')):
        resolve(params)

def test_an_arn_with_no_account_fails_rather_than():
    """An ARN with no account fails rather than dropping the label"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False, IsPutRowsEndpoint=True, TableResourceArn='arn:aws:s3tables:us-east-1::bucket/example-bucket')
    with pytest.raises(EndpointError, match=re.escape('The S3 Tables PutRows data-plane endpoint requires an s3tables ARN with a valid account ID')):
        resolve(params)

def test_an_arn_from_another_service_is_not_a_sou():
    """An ARN from another service is not a source of account labels"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False, IsPutRowsEndpoint=True, TableResourceArn='arn:aws:s3:us-east-1:111122223333:accesspoint/example')
    with pytest.raises(EndpointError, match=re.escape('The S3 Tables PutRows data-plane endpoint requires an s3tables ARN with a valid account ID')):
        resolve(params)

def test_an_unparseable_arn_fails_rather_than_dro():
    """An unparseable ARN fails rather than dropping the label"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False, IsPutRowsEndpoint=True, TableResourceArn='example-bucket')
    with pytest.raises(EndpointError, match=re.escape('The S3 Tables PutRows data-plane endpoint requires an s3tables ARN with a valid account ID')):
        resolve(params)

def test_an_arn_account_that_is_not_a_single_host():
    """An ARN account that is not a single host label is rejected"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False, IsPutRowsEndpoint=True, TableResourceArn='arn:aws:s3tables:us-east-1:1111.2222:bucket/example-bucket')
    with pytest.raises(EndpointError, match=re.escape('The S3 Tables PutRows data-plane endpoint requires an s3tables ARN with a valid account ID')):
        resolve(params)

def test_a_cross_region_arn_is_rejected_at_resolu():
    """A cross-region ARN is rejected at resolution rather than by the service"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False, IsPutRowsEndpoint=True, TableResourceArn='arn:aws:s3tables:us-west-2:111122223333:bucket/example-bucket')
    with pytest.raises(EndpointError, match=re.escape('The addressed ARN is in region us-west-2 but the client is configured for us-east-1')):
        resolve(params)

def test_a_cross_partition_arn_names_the_partitio():
    """A cross-partition ARN names the partition mismatch, not the region"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False, IsPutRowsEndpoint=True, TableResourceArn='arn:aws-cn:s3tables:cn-north-1:111122223333:bucket/example-bucket')
    with pytest.raises(EndpointError, match=re.escape('The addressed ARN is in partition aws-cn but the client resolves to aws')):
        resolve(params)

def test_an_endpoint_override_wins_for_a_data_pla():
    """An endpoint override wins for a data-plane operation, which is how alpha and gamma are targeted"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False, IsPutRowsEndpoint=True, TableResourceArn='arn:aws:s3tables:us-east-1:111122223333:bucket/example-bucket', Endpoint='https://s3tables-alpha.us-east-1.amazonaws.com')
    result = resolve(params)
    assert result.url == 'https://s3tables-alpha.us-east-1.amazonaws.com'

def test_a_gamma_override_keeps_the_account_label():
    """A gamma override keeps the account label, which its zone serves by wildcard"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False, IsPutRowsEndpoint=True, TableResourceArn='arn:aws:s3tables:us-east-1:111122223333:bucket/example-bucket', Endpoint='https://putrows.s3tables-data-gamma.us-east-1.api.aws')
    result = resolve(params)
    assert result.url == 'https://111122223333.putrows.s3tables-data-gamma.us-east-1.api.aws'

def test_a_path_on_the_override_is_preserved_afte():
    """A path on the override is preserved after the account label"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False, IsPutRowsEndpoint=True, TableResourceArn='arn:aws:s3tables:us-east-1:111122223333:bucket/example-bucket', Endpoint='https://putrows.s3tables-data-gamma.us-east-1.api.aws/base')
    result = resolve(params)
    assert result.url == 'https://111122223333.putrows.s3tables-data-gamma.us-east-1.api.aws/base'

def test_an_override_with_no_usable_account_fails():
    """An override with no usable account fails rather than dropping the label"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False, IsPutRowsEndpoint=True, TableResourceArn='arn:aws:s3tables:us-east-1::bucket/example-bucket', Endpoint='https://putrows.s3tables-data-gamma.us-east-1.api.aws')
    with pytest.raises(EndpointError, match=re.escape('The S3 Tables PutRows data-plane endpoint requires an s3tables ARN with a valid account ID')):
        resolve(params)

def test_isputrowsendpoint_explicitly_false_stays():
    """IsPutRowsEndpoint explicitly false stays on the control plane"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False, IsPutRowsEndpoint=False)
    result = resolve(params)
    assert result.url == 'https://s3tables.us-east-1.amazonaws.com'

def test_an_un_annotated_operation_leaves_isputro():
    """An un-annotated operation leaves IsPutRowsEndpoint unset and stays on the control plane"""
    params = EndpointParams(Region='us-east-1', UseFIPS=False, UseDualStack=False)
    result = resolve(params)
    assert result.url == 'https://s3tables.us-east-1.amazonaws.com'