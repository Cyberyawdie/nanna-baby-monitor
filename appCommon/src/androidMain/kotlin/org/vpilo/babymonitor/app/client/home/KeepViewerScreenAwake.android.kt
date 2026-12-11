package org.vpilo.babymonitor.app.client.home

import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.ui.platform.LocalView

@Composable
internal actual fun KeepViewerScreenAwake(enabled: Boolean) {
    if (enabled) {
        val view = LocalView.current
        DisposableEffect(view, enabled) {
            val previous = view.keepScreenOn
            view.keepScreenOn = true
            onDispose { view.keepScreenOn = previous }
        }
    }
}
