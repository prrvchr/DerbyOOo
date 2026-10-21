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

from derby.setup.setupjob import SetupJob

from derby.helper import getExtensions

from derby.jdbcdriver.configuration import g_agent
from derby.jdbcdriver.configuration import g_java
from derby.jdbcdriver.configuration import g_protocol
from derby.jdbcdriver.configuration import g_script
from derby.jdbcdriver.configuration import g_service

from derby.configuration import g_extension

# pythonloader looks for a static g_ImplementationHelper variable
g_ImplementationHelper = unohelper.ImplementationHelper()
g_ImplementationName = 'io.github.prrvchr.DerbyOOo.Setup'
g_ServiceNames = ('io.github.prrvchr.DerbyOOo.Setup',
                  'com.sun.star.task.Job')


class Setup(SetupJob):
    _implementation = g_ImplementationName
    _services = g_ServiceNames

    def _getSetupKwargs(self):
        return {'java': (g_extension, g_java, g_script),
                'agent': (g_service, g_protocol, g_agent),
                'python': True,
                'extensions': getExtensions()}


g_ImplementationHelper.addImplementation(Setup,
                                         g_ImplementationName,
                                         g_ServiceNames)
