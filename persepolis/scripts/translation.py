# -*- coding: utf-8 -*-

#    This program is free software: you can redistribute it and/or modify
#    it under the terms of the GNU General Public License as published by
#    the Free Software Foundation, either version 3 of the License, or
#    (at your option) any later version.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU General Public License for more details.
#
#    You should have received a copy of the GNU General Public License
#    along with this program.  If not, see <http://www.gnu.org/licenses/>.

"""Central management of the application-wide Qt translator.

A single translator is installed for the whole application instead of one per
window.  Changing the locale removes the old translator and installs a new one;
Qt then sends a QEvent.LanguageChange to every widget, so widgets that
implement changeEvent() can retranslate themselves immediately.
"""
try:
    from PySide6.QtCore import QCoreApplication, QLocale, QTranslator
except ImportError:
    from PyQt5.QtCore import QCoreApplication, QLocale, QTranslator

_translator = None
_setting = None


def init(setting):
    """Install the locale stored in *setting*. Call once at application startup."""
    global _setting
    _setting = setting
    set_locale()


def set_locale(locale=None):
    """Switch the application locale at runtime.

    Returns True if a translation file was found and installed.
    """
    global _translator

    if locale is None:
        locale = str(_setting.value('settings/locale')) if _setting is not None else None
    if not locale:
        return False

    QLocale.setDefault(QLocale(locale))

    # Removing and installing a translator both make Qt send LanguageChange.
    if _translator is not None:
        QCoreApplication.removeTranslator(_translator)
        _translator = None

    translator = QTranslator()
    if translator.load(':/translations/locales/ui_' + locale, 'ts'):
        QCoreApplication.installTranslator(translator)
        _translator = translator
        return True

    return False
