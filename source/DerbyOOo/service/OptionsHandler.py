#!
# -*- coding: utf-8 -*-

"""
╔════════════════════════════════════════════════════════════════════════════════════╗
║                                                                                    ║
║   Copyright (c) 2020-26 https://prrvchr.github.io                                  ║
║                                                                                    ║
║   This Source Code Form is subject to the terms of the Mozilla Public              ║
║   License, v. 2.0. If a copy of the MPL was not distributed with this              ║
║   file, You can obtain one at https://mozilla.org/MPL/2.0/.                        ║
║                                                                                    ║
╚════════════════════════════════════════════════════════════════════════════════════╝
"""

import unohelper

from com.sun.star.awt import XContainerWindowEventHandler

from com.sun.star.lang import XServiceInfo

from derby.options.optionsmanager import OptionsManager

from derby.logger.helper import getLogger

from derby.logger.decorator import log_exception

from derby.configuration import g_basename
from derby.configuration import g_defaultlog
from derby.configuration import g_memory

# pythonloader looks for a static g_ImplementationHelper variable
g_ImplementationHelper = unohelper.ImplementationHelper()
g_ImplementationName = 'io.github.prrvchr.DerbyOOo.OptionsHandler'
g_ServiceNames = ("io.github.prrvchr.DerbyOOo.OptionsHandler", )


class OptionsHandler(unohelper.Base,
                     XServiceInfo,
                     XContainerWindowEventHandler):
    def __init__(self, ctx):
        self._ctx = ctx
        self._manager = None
        self._logger = getLogger(ctx, g_defaultlog, g_basename)

    # XContainerWindowEventHandler
    @log_exception(30101, default=False)
    def callHandlerMethod(self, window, event, method):
        handled = False
        if method == 'external_event':
            if event == 'initialize':
                self._manager = OptionsManager(self._ctx, window, self._logger, g_memory)
                handled = True
            elif event == 'back':
                self._manager.loadSetting()
                handled = True
            elif event == 'ok':
                self._manager.saveSetting()
                handled = True
        return handled

    def getSupportedMethodNames(self):
        return ('external_event', )

    # XServiceInfo
    def supportsService(self, service):
        return g_ImplementationHelper.supportsService(g_ImplementationName, service)

    def getImplementationName(self):
        return g_ImplementationName

    def getSupportedServiceNames(self):
        return g_ImplementationHelper.getSupportedServiceNames(g_ImplementationName)


g_ImplementationHelper.addImplementation(OptionsHandler,                  # UNO object class
                                         g_ImplementationName,            # Implementation name
                                         g_ServiceNames)                  # List of implemented services
