# Transcribed by eye from page images of lit/eclipse/dyson1920.pdf, pages 319 and 323-325 (Principe; measures by Eddington).
# Co-ordinates in units of 5 mm (about 5 arc minutes); differences in units of the fifth decimal (0.003 arcsec); plate constants in the same units per unit of co-ordinate.
XY = {11: (1.39, 12.40), 5: (12.40, 2.93), 4: (17.34, 18.72), 3: (17.48, 17.60), 6: (19.87, 24.99), 10: (22.60, 27.21)}
EX34 = {11: -76, 5: -79, 4: -54, 3: -69, 6: 3, 10: 17}      # three-quarters of the full Einstein displacement in x, as printed
EXU = {11: -101, 4: -72, 3: -92, 6: 4, 10: 23}                # full, as printed for plate U
EY = {11: 6, 5: -127, 4: 234, 3: 272, 6: 136, 10: 114}        # full Einstein displacement in y (184 alpha_y)
AY = {11: 0.03, 5: -0.69, 4: 1.27, 3: 1.48, 6: 0.74, 10: 0.62}
# each comparison: theoretical constants (a, b = d, e), stars, dx, dy, printed D1x, D1y, printed orientation, printed delta kappa, printed limb value
CMPS = {
 'X-G1': dict(a=3.8, b=6.9, e=38.6, stars=[11, 5, 4, 3, 6], dx=[-3916, -5518, -2869, -2924, -1568], dy=[6398, 4121, 4512, 4236, 4148], d1x=[-4007, -5585, -3064, -3111, -1815], d1y=[5909, 3922, 3670, 3436, 3046], theta=163, dk=20, limb=1.94, rx=[15, -16, -101, 54, 48], ry=[5, -55, 137, -112, 24]),
 'X-H1': dict(a=3.8, b=8.3, e=38.6, stars=[11, 5, 4, 3, 6], dx=[7290, 6751, 7126, 7320, 7429], dy=[1586, 858, 1881, 1785, 1909], d1x=[7182, 6680, 6905, 7108, 7147], d1y=[1095, 642, 1015, 961, 779], theta=10, dk=-33, limb=1.44, rx=[235, -168, -134, 100, -31], ry=[172, -38, 23, -67, -89]),
 'W-D1': dict(a=4.9, b=6.5, e=39.7, stars=[5, 4, 3, 6, 10], dx=[2450, 3948, 3834, 4525, 5199], dy=[5320, 5745, 5911, 5628, 5616], d1x=[2370, 3741, 3634, 4266, 4911], d1y=[5123, 4889, 5098, 4507, 4389], theta=91, dk=-21, limb=1.55, rx=[40, -59, -44, -181, 244], ry=[70, -75, 109, -129, 24]),
 'W-I2': dict(a=4.0, b=9.1, e=38.8, stars=[5, 4, 3, 6, 10], dx=[5050, 4732, 4622, 4635, 4764], dy=[-6824, -5751, -5609, -5425, -5109], d1x=[4973, 4493, 4392, 4329, 4426], d1y=[-7051, -6635, -6451, -6576, -6371], theta=-30, dk=-9, limb=1.67, rx=[46, 7, -108, -45, 90], ry=[-15, -108, 34, -27, 118])}
CHECK_A = [32.7, 30.4, 35.8, 32.1, 25.2]; CHECK_E = [32.1, 31.4, 42.1, 45.0, 35.7]   # Table XIII, corrected constants a', e'; means adopted 31.2 and 37.3
