package com.kaminwaechter.simulator;

import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertTrue;

import org.junit.Test;

public class MainActivityTest {
    @Test
    public void loadsInitialPageWhenThereIsNoSavedState() {
        assertTrue(MainActivity.shouldLoadInitialPage(false, false));
    }

    @Test
    public void doesNotReloadWhenWebViewStateIsRestored() {
        assertFalse(MainActivity.shouldLoadInitialPage(true, true));
    }

    @Test
    public void loadsInitialPageWhenWebViewStateCannotBeRestored() {
        assertTrue(MainActivity.shouldLoadInitialPage(true, false));
    }
}
