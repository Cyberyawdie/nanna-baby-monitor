import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'appCommon/src'
PACKAGE = 'kotlin/org/vpilo/babymonitor/app/client/home'

class ViewerKeepAwake(unittest.TestCase):
    def test_viewer_owns_an_opt_in_scoped_to_connected_video(self):
        source = (ROOT / 'commonMain' / PACKAGE / 'ClientHomeScreen.kt').read_text()
        self.assertIn('var keepScreenAwake by rememberSaveable { mutableStateOf(false) }', source)
        self.assertIn('KeepViewerScreenAwake(keepScreenAwake && canKeepScreenAwake)', source)
        self.assertIn('state.connectionState is ConnectionState.Connected && state.isVideoPlaying', source)
        self.assertIn('selected = keepScreenAwake', source)

    def test_android_releases_the_display_request_on_disposal(self):
        platform = ROOT / 'androidMain' / PACKAGE / 'KeepViewerScreenAwake.android.kt'
        self.assertTrue(platform.is_file(), 'Android viewer has no display wake implementation')
        source = platform.read_text()
        self.assertIn('DisposableEffect(view, enabled)', source)
        self.assertIn('onDispose { view.keepScreenOn = previous }', source)
        self.assertIn('if (enabled)', source)

if __name__ == '__main__':
    unittest.main()
