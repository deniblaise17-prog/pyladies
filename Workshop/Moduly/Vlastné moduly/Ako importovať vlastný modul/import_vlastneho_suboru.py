#U vlastného modulu fungujú obe zápisy
from prevody import na_celsia
print('100 °F je', round(na_celsia(100), 1), '°C.')

import prevody
print('0 °C je', prevody.na_fahrenheity(0), '°F.')