# -*- coding: utf-8 -*-
"""Setup tests for this package."""
from et.customizations.testing import (  # noqa: E501
    ET_CUSTOMIZATIONS_INTEGRATION_TESTING,
)
from plone import api
from plone.app.testing import setRoles
from plone.app.testing import TEST_USER_ID

import unittest


try:
    from Products.CMFPlone.utils import get_installer
except ImportError:
    get_installer = None


class TestSetup(unittest.TestCase):
    """Test that et.customizations is properly installed."""

    layer = ET_CUSTOMIZATIONS_INTEGRATION_TESTING

    def setUp(self):
        """Custom shared utility setup for tests."""
        self.portal = self.layer["portal"]
        if get_installer:
            self.installer = get_installer(self.portal, self.layer["request"])
        else:
            self.installer = api.portal.get_tool("portal_quickinstaller")

    def test_product_installed(self):
        """Test if et.customizations is installed."""
        self.assertTrue(self.installer.is_product_installed("et.customizations"))

    def test_browserlayer(self):
        """Test that IEtCustomizationsLayer is registered."""
        from et.customizations.interfaces import IEtCustomizationsLayer
        from plone.browserlayer import utils

        self.assertIn(IEtCustomizationsLayer, utils.registered_layers())


class TestUninstall(unittest.TestCase):

    layer = ET_CUSTOMIZATIONS_INTEGRATION_TESTING

    def setUp(self):
        self.portal = self.layer["portal"]
        if get_installer:
            self.installer = get_installer(self.portal, self.layer["request"])
        else:
            self.installer = api.portal.get_tool("portal_quickinstaller")
        roles_before = api.user.get_roles(TEST_USER_ID)
        setRoles(self.portal, TEST_USER_ID, ["Manager"])
        self.installer.uninstall_product("et.customizations")
        setRoles(self.portal, TEST_USER_ID, roles_before)

    def test_product_uninstalled(self):
        """Test if et.customizations is cleanly uninstalled."""
        self.assertFalse(self.installer.is_product_installed("et.customizations"))

    def test_browserlayer_removed(self):
        """Test that IEtCustomizationsLayer is removed."""
        from et.customizations.interfaces import IEtCustomizationsLayer
        from plone.browserlayer import utils

        self.assertNotIn(IEtCustomizationsLayer, utils.registered_layers())
