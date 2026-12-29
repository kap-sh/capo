$version: "2.0"

namespace com.amazonaws.kinesisvideowebrtcstorage

use capo#positional

apply JoinStorageSession @positional(["channelArn"])
apply JoinStorageSessionAsViewer @positional(["channelArn"])
