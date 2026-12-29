$version: "2.0"

namespace com.amazonaws.appconfigcloudextension

use capo#positional

apply GetConfiguration @positional(["application", "environment"])
apply GetFlag @positional(["application", "environment"])
