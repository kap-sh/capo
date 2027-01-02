"""Generated from Smithy shape ``com.amazonaws.iotsitewise#PutStorageConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.disallow_ingest_null_na_n
    import capo_iotsitewise.types.disassociated_data_storage_state
    import capo_iotsitewise.types.multi_layer_storage
    import capo_iotsitewise.types.retention_period
    import capo_iotsitewise.types.storage_type
    import capo_iotsitewise.types.warm_tier_retention_period
    import capo_iotsitewise.types.warm_tier_state


class PutStorageConfigurationRequest(TypedDict, closed=True):
    storage_type: "capo_iotsitewise.types.storage_type.StorageType"
    """<p>The storage tier that you specified for your data. The <code>storageType</code> parameter can be one of the following values:</p> <ul> <li> <p> <code>SITEWISE_DEFAULT_STORAGE</code> – IoT SiteWise saves your data into the hot tier. The hot tier is a service-managed database.</p> </li> <li> <p> <code>MULTI_LAYER_STORAGE</code> – IoT SiteWise saves your data in both the cold tier and the hot tier. The cold tier is a customer-managed Amazon S3 bucket.</p> </li> </ul>"""
    multi_layer_storage: NotRequired[
        "capo_iotsitewise.types.multi_layer_storage.MultiLayerStorage"
    ]
    """<p>Identifies a storage destination. If you specified <code>MULTI_LAYER_STORAGE</code> for the storage type, you must specify a <code>MultiLayerStorage</code> object.</p>"""
    disassociated_data_storage: NotRequired[
        "capo_iotsitewise.types.disassociated_data_storage_state.DisassociatedDataStorageState"
    ]
    """<p>Contains the storage configuration for time series (data streams) that aren't associated with asset properties. The <code>disassociatedDataStorage</code> can be one of the following values:</p> <ul> <li> <p> <code>ENABLED</code> – IoT SiteWise accepts time series that aren't associated with asset properties.</p> <important> <p>After the <code>disassociatedDataStorage</code> is enabled, you can't disable it.</p> </important> </li> <li> <p> <code>DISABLED</code> – IoT SiteWise doesn't accept time series (data streams) that aren't associated with asset properties.</p> </li> </ul> <p>For more information, see <a href="https://docs.aws.amazon.com/iot-sitewise/latest/userguide/data-streams.html">Data streams</a> in the <i>IoT SiteWise User Guide</i>.</p>"""
    retention_period: NotRequired[
        "capo_iotsitewise.types.retention_period.RetentionPeriod"
    ]
    warm_tier: NotRequired["capo_iotsitewise.types.warm_tier_state.WarmTierState"]
    """<p>A service managed storage tier optimized for analytical queries. It stores periodically uploaded, buffered and historical data ingested with the CreaeBulkImportJob API.</p>"""
    warm_tier_retention_period: NotRequired[
        "capo_iotsitewise.types.warm_tier_retention_period.WarmTierRetentionPeriod"
    ]
    """<p>Set this period to specify how long your data is stored in the warm tier before it is deleted. You can set this only if cold tier is enabled.</p>"""
    disallow_ingest_null_na_n: NotRequired[
        "capo_iotsitewise.types.disallow_ingest_null_na_n.DisallowIngestNullNaN"
    ]
    """<p>Describes the configuration for ingesting NULL and NaN data. By default the feature is allowed. The feature is disallowed if the value is <code>true</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutStorageConfigurationRequest) -> dict:
    out: dict = {}
    import capo_iotsitewise.types.storage_type

    out["storageType"] = capo_iotsitewise.types.storage_type._serialize_json(
        value["storage_type"]
    )
    if "multi_layer_storage" in value:
        import capo_iotsitewise.types.multi_layer_storage

        out["multiLayerStorage"] = (
            capo_iotsitewise.types.multi_layer_storage._serialize_json(
                value["multi_layer_storage"]
            )
        )
    if "disassociated_data_storage" in value:
        import capo_iotsitewise.types.disassociated_data_storage_state

        out["disassociatedDataStorage"] = (
            capo_iotsitewise.types.disassociated_data_storage_state._serialize_json(
                value["disassociated_data_storage"]
            )
        )
    if "retention_period" in value:
        import capo_iotsitewise.types.retention_period

        out["retentionPeriod"] = (
            capo_iotsitewise.types.retention_period._serialize_json(
                value["retention_period"]
            )
        )
    if "warm_tier" in value:
        import capo_iotsitewise.types.warm_tier_state

        out["warmTier"] = capo_iotsitewise.types.warm_tier_state._serialize_json(
            value["warm_tier"]
        )
    if "warm_tier_retention_period" in value:
        import capo_iotsitewise.types.warm_tier_retention_period

        out["warmTierRetentionPeriod"] = (
            capo_iotsitewise.types.warm_tier_retention_period._serialize_json(
                value["warm_tier_retention_period"]
            )
        )
    if "disallow_ingest_null_na_n" in value:
        out["disallowIngestNullNaN"] = value["disallow_ingest_null_na_n"]
    return out
