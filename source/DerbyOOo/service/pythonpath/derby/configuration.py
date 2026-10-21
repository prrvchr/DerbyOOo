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

# General configuration
g_catalog = 'Derby'
g_dbname = g_catalog
g_extension = f'{g_dbname}OOo'
g_identifier = f'io.github.prrvchr.{g_extension}'
g_service = f'{g_identifier}.Driver'

# DataBase configuration
g_protocol = 'juda:derby:'
g_url = 'sdbc:embedded:derby'
g_user = ''
g_options = ';user=SA'
g_create = ';create=true'
g_exist = ''
g_path = True
g_driver = ''
g_shutdown = ';shutdown=true'

g_memory = 'juda:derby:memory:dbversion;create=true'

g_defaultlog = f'{g_identifier}.Driver'
g_errorlog = f'{g_identifier}.Error'
g_basename = 'Driver'

g_version = '1.4.0'
