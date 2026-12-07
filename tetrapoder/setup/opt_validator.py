# -*- coding: UTF-8 -*-

'''
Module
    opt_validator.py
Copyright
    Copyright (C) 2027 Vladimir Roncevic <elektron.ronca@gmail.com>
    tetrapoder is free software: you can redistribute it and/or modify it
    under the terms of the GNU General Public License as published by the
    Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.
    tetrapoder is distributed in the hope that it will be useful, but
    WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
    See the GNU General Public License for more details.
    You should have received a copy of the GNU General Public License along
    with this program. If not, see <http://www.gnu.org/licenses/>.
Info
    Validator for tetrapoder bundle options.
'''

from __future__ import annotations

from collections.abc import Mapping

from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.validation.check_type import istype
from ats_utilities.validation.check_value import not_none

from tetrapoder.setup.keys import TetrapoderBundleKeys
from tetrapoder.setup.options import TetrapoderBundleOptions

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/tetrapoder/blob/dev/LICENSE'
__version__ = '1.0.1'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class TetrapoderBundleOptionsValidator:
    '''
        Validator for the tetrapoder bundle options.

        It defines:

            :methods:
                | validate - Validates the tetrapoder bundle options.
                | is_valid - Checks if the tetrapoder bundle options are valid.
    '''

    @classmethod
    def validate(cls, options: TetrapoderBundleOptions) -> None:
        '''
            Validates the tetrapoder bundle options.

            :param options: The tetrapoder bundle options to be validated.
            :exceptions:
                | ATSValueError: The options must be provided.
                | ATSTypeError: The options must be a Mapping and match expected types.
        '''
        ctx: str = 'tetrapoder_bundle_options_validator::validate(...)'
        msg_opts_none: str = 'the tetrapoder bundle options must be provided'
        msg_opts_istype: str = 'the tetrapoder bundle options must be a Mapping'

        not_none(options, ctx, msg_opts_none)
        istype(options, Mapping, ctx, msg_opts_istype)

        for attr_name, expected_type in TetrapoderBundleKeys.get_option_to_type().items():
            if attr_name in options:
                attr_label: str = attr_name.replace('_', ' ')
                msg_attr_istype: str = f'the {attr_label} must be an instance of {expected_type.__name__}'
                istype(options[attr_name], expected_type, ctx, msg_attr_istype)

    @classmethod
    def is_valid(cls, options: TetrapoderBundleOptions) -> bool:
        '''
            Checks if the tetrapoder bundle options are valid.

            :param options: The tetrapoder bundle options to check.
            :return: True if valid, False otherwise.
            :exceptions: None.
        '''
        try:
            cls.validate(options)
            return True
        except (ATSValueError, ATSTypeError):
            return False
