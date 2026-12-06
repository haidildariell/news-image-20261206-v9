"""News in one image: Sunday 6 December 2026.

Draws a one-page light-paper newspaper that sums up the world news of
Sunday 6 December 2026 and writes it to /output/entry.png.

Standard library only. No network, no system fonts at run time: all text
is drawn from the 2-bit bitmap atlas embedded below (DejaVu Sans glyphs
rendered once, at build time, into that data file). The program reads
only its own repository files and writes only the output image, so both
runs produce identical bytes.
"""

import base64
import binascii
import os
import struct
import zlib

import json as _json
FONT_JSON = 'eyJzaXplIjoxNiwiZm9udHMiOnsiUkVHIjp7ImFzY2VudCI6MTUsImRlc2NlbnQiOjQsIm'
FONT_B64_0 = 'dseXBocyI6eyJBIjpbMTEsMTIsMCwzLCJBTGdBQS9BQUh0QUFzNEFEaXdBdEhRRHdQQWVBdEMvLzRPQUN4MEFIYkFBTyIsMTAuOT'
FONT_B64_1 = 'VdLCJCIjpbOSwxMiwxLDMsImYva2RCOGRBZGRBZGRCOGYvMGRBdGRBT2RBUGRBT2RBdGYvayIsMTAuOThdLCJDIjpbMTEsMTIsMC'
FONT_B64_2 = 'wzLCJBYitRSGtMUjRBRkxBQUE0QUFEZ0FBT0FBQTRBQUN3QUFIZ0FVSGtMUUcvayIsMTEuMTddLCJEIjpbMTEsMTIsMSwzLCJmL2'
FONT_B64_3 = 'tCMEc0SFFCNGRBQ3gwQUhYUUFkZEFCMTBBSFhRQXNkQUhoMEc0SC81QSIsMTIuMzNdLCJFIjpbOSwxMiwxLDMsImYvOGRBQWRBQW'
FONT_B64_4 = 'RBQWRBQWYvNGRBQWRBQWRBQWRBQWRBQWYvOCIsMTAuMTFdLCJGIjpbOCwxMiwxLDMsImYvMTBBSFFBZEFCMEFILzhkQUIwQUhRQW'
FONT_B64_5 = 'RBQjBBSFFBIiw5LjJdLCJHIjpbMTIsMTIsMCwzLCJBYi9nQjVCOEhnQUlMQUFBT0FBQU9BQUFPQVA4T0FBc0xBQXNIZ0FzQjVCOE'
FONT_B64_6 = 'FiL2siLDEyLjQxXSwiSCI6WzEwLDEyLDEsMywiZEFEblFBNTBBT2RBRG5RQTUvLytkQURuUUE1MEFPZEFEblFBNTBBTyIsMTIuMD'
FONT_B64_7 = 'NdLCJJIjpbMywxMiwxLDMsImRkZGRkZGRkZGRkZCIsNC43Ml0sIkoiOls1LDE1LC0xLDMsIkIwSFFkQjBIUWRCMEhRZEIwSFF0Q3'
FONT_B64_8 = 'dlUGdBPT0iLDQuNzJdLCJLIjpbMTAsMTIsMSwzLCJkQWZIUWZCMGZBZGZBSHVBQi9BQWU0QUhiZ0IwdUFkQzBIUUxSMEF0IiwxMC'
FONT_B64_9 = '41XSwiTCI6WzgsMTIsMSwzLCJkQUIwQUhRQWRBQjBBSFFBZEFCMEFIUUFkQUIwQUgvLyIsOC45Ml0sIk0iOlsxMiwxMiwxLDMsIm'
FONT_B64_10 = 'ZBQjlmZ0M5ZXdEdGQwSGRjNEtkY3NOZGNkY2RjTzRkY0gwZGNEd2RjQUFkY0FBZCIsMTMuODFdLCJOIjpbMTAsMTIsMSwzLCJmQU'
FONT_B64_11 = 'hYNEIxN0FkZDRIWExCMXc0ZGNMSFhBNTF3TGRjQTdYQUwxd0E5IiwxMS45N10sIk8iOlsxMiwxMiwwLDMsIkFiK0FDNEgwSGdBOE'
FONT_B64_12 = 'xBQWRPQUFlT0FBT09BQU9PQUFlTEFBZEhnQThDNEgwQWIrQSIsMTIuNTldLCJQIjpbOSwxMiwxLDMsImYvZ2RDNGRBOGRBc2RBOG'
FONT_B64_13 = 'RDNGYvZ2RBQWRBQWRBQWRBQWRBQSIsOS42Nl0sIlEiOlsxMiwxNCwwLDMsIkFiK0FDNEgwSGdBOExBQWRPQUFlT0FBT09BQU9PQU'
FONT_B64_14 = 'FlTEFBZEhnQThDNEgwQWIvQUFBTFFBQUMwIiwxMi41OV0sIlIiOlsxMCwxMiwxLDMsImYvZ0hRZUIwQ3dkQXNIUUxCMEhnZi9nSF'
FONT_B64_15 = 'F0QjBEd2RBZEhRRHgwQWQiLDExLjEyXSwiUyI6WzksMTIsMSwzLCJIL2dlQjQ4QUU0QUF0QUFQNUFCcjBBQThBQXRnQXQ5QjRiL2'
FONT_B64_16 = 'ciLDEwLjE2XSwiVCI6WzExLDEyLC0xLDMsIlAvLzhBT0FBQTRBQURnQUFPQUFBNEFBRGdBQU9BQUE0QUFEZ0FBT0FBQTRBIiw5Lj'
FONT_B64_17 = 'c4XSwiVSI6WzEwLDEyLDEsMywic0FIYkFCMndBZHNBSGJBQjJ3QWRzQUhiQUIyd0FkZEFMRDBMZ0wvUSIsMTEuNzJdLCJWIjpbMT'
FONT_B64_18 = 'EsMTIsMCwzLCJzQUE1MEFIVGdBOExBRGdkQXRBOER3QzBkQURpd0FMT0FBZTBBQS9BQUM0QSIsMTAuOTVdLCJXIjpbMTYsMTIsMC'
FONT_B64_19 = 'wzLCJkQVBBSFRnSDBDdzRDdEE0TEE2Z2VCME5jSFFlSEhTd0RpdzA0QXM0S09BSGRDM1FCN0Fld0FQd0Q0QUM0QXVBIiwxNS44M1'
FONT_B64_20 = '0sIlgiOlsxMSwxMiwwLDMsIkxBRHdPQXRBZEhnQXM4QUEvUUFDNEFBUHdBQzNnQWVMUUR3UEF0QWVIZ0F0IiwxMC45N10sIlkiOl'
FONT_B64_21 = 'sxMCwxMiwwLDMsInNBSGpnRHdkQzBDeDRBZThBQjlBQU9BQURnQUE0QUFPQUFEZ0FBNEEiLDkuNzhdLCJaIjpbMTEsMTIsMCwzLC'
FONT_B64_22 = 'JQLy93QUFmQUFEMEFBOUFBTGdBQjhBQWZRQUQwQUF1QUFId0FCOUFBSC8vOSIsMTAuOTddLCJhIjpbOSw5LDAsNiwiSC9nQUJzQU'
FONT_B64_23 = 'FkQy85TFFOT0FkT0F0TFJ0QytOQSIsOS44MV0sImIiOls5LDEyLDEsMywic0FBc0FBc0FBc3ZndVIwdEFzc0Fkc0Fkc0FkdEFzdV'
FONT_B64_24 = 'Iwc3ZnIiwxMC4xNl0sImMiOls4LDksMCw2LCJCdmtlUml3QU9BQTRBRGdBTEFBZVJnYjUiLDguOF0sImQiOls5LDEyLDAsMywiQU'
FONT_B64_25 = 'FLQUFLQUFLQi9hSGh1UEFlT0FPTkFPT0FPUEFlSGh1Qi9hIiwxMC4xNl0sImUiOls5LDksMCw2LCJCdjBIa3RMQU9PQUxQLy9PQU'
FONT_B64_26 = 'FMQUFIa2FCdjRBIiw5Ljg0XSwiZiI6WzYsMTIsMCwzLCJCL0RnSFF2K0hRSFFIUUhRSFFIUUhRSFEiLDUuNjRdLCJnIjpbOSwxMi'
FONT_B64_27 = 'wwLDYsIkIvYUhodVBBZU9BT05BT09BT1BBZUhodUIvZUFBT0NSdEIvayIsMTAuMTZdLCJoIjpbOCwxMiwxLDMsInNBQ3dBTEFBc3'
FONT_B64_28 = 'ZpNUxiUU9zQXF3QzdBTHNBdXdDN0FMIiwxMC4xNF0sImkiOlsyLDEyLDEsMywidXd1N3U3dTciLDQuNDVdLCJqIjpbNCwxNSwtMS'
FONT_B64_29 = 'wzLCJDd3NBQ3dzTEN3c0xDd3NMQ3c1OSIsNC40NV0sImsiOls5LDEyLDEsMywic0FBc0FBc0FBc0I0c0xRc3RBdTBBdmdBdDRBc2'
FONT_B64_30 = 'VBc0hnc0I0Iiw5LjI3XSwibCI6WzIsMTIsMSwzLCJ1N3U3dTd1NyIsNC40NV0sIm0iOlsxNCw5LDEsNiwic3ZSL0M1TFllTFFQQW'
FONT_B64_31 = 'NzQTRCMndEZ0hiQU9BZHNBNEIyd0RnSGJBT0FkQT0iLDE1LjU5XSwibiI6WzgsOSwxLDYsInN2aTVMYlFPc0Fxd0M3QUxzQXV3Qz'
FONT_B64_32 = 'dBTCIsMTAuMTRdLCJvIjpbOSw5LDAsNiwiQi9rSGhzUEFPT0FMT0FMT0FMUEFPSGhzQi9rQSIsOS44XSwicCI6WzksMTIsMSw2LC'
FONT_B64_33 = 'Jzdmd1UjB0QXNzQWRzQWRzQWR0QXN1UjBzdmdzQUFzQUFzQUEiLDEwLjE2XSwicSI6WzksMTIsMCw2LCJCL2FIaHVQQWVPQU9OQU'
FONT_B64_34 = '9PQU9QQWVIaHVCL2FBQUtBQUtBQUsiLDEwLjE2XSwiciI6WzYsOSwxLDYsInN1dVF0QXNBc0FzQXNBc0FzQUE9Iiw2LjU4XSwicy'
FONT_B64_35 = 'I6WzgsOSwwLDYsIkMvUTVHRFFBUFFBYjlBQnRBQTRrSFJ2MCIsOC4zNF0sInQiOls2LDExLDAsNCwiTEFMQXYvTEFMQUxBTEFMQU'
FONT_B64_36 = 'xBSFFDL0E9Iiw2LjI4XSwidSI6WzgsOSwxLDYsInNBNndEckFPc0E2d0RyQU9zQjQ0YmgvZSIsMTAuMTRdLCJ2IjpbOSw5LDAsNi'
FONT_B64_37 = 'wiZEFMT0FPTEFzSFE0RGgwQ3l3QjNnQS9RQWZBQSIsOS40N10sInciOlsxMyw5LDAsNiwiZEI0SFRndkJ3c093c0xITk9CMnluUU'
FONT_B64_38 = '9vdHdDOUg4QWZBK0FId0xRQSIsMTMuMDldLCJ4IjpbOSw5LDAsNiwiUEFkSGc0QzJ3QXZRQWZBQS9nQ3kwTFE4ZUFlQSIsOS40N1'
FONT_B64_39 = '0sInkiOls5LDEyLDAsNiwiZEFMT0FOTEFzRFE0Q3gwQjJ3QTdRQXZBQWVBQWRBQThBTDBBIiw5LjQ3XSwieiI6WzgsOSwwLDYsIl'
FONT_B64_40 = 'AvNEFIZ0I4QVBBRDBBdEFIZ0I0QUgvKyIsOC40MV0sIjAiOls5LDEyLDEsMywiQytRUFN3ZEE0c0FzNEFzNEFzNEFzNEFzc0FzZE'
FONT_B64_41 = 'E0UFN3QytRIiwxMC4xOV0sIjEiOls4LDEyLDEsMywiRzlCbTBBTFFBdEFDMEFMUUF0QUMwQUxRQXRBQzBELysiLDEwLjE5XSwiMi'
FONT_B64_42 = 'I6WzgsMTIsMSwzLCJMK0QwZklBZEFBNEFIUUE4QUxRQzBBdEFMZ0I0QVAvKyIsMTAuMTldLCIzIjpbOCwxMiwxLDMsIkgrUmtiUU'
FONT_B64_43 = 'FPQUE0QUxBLzBBRzBBRHdBTEFBNlFiVy9rIiwxMC4xOV0sIjQiOlsxMCwxMiwwLDMsIkFDNEFCK0FBM2dBczRBZE9BT0RnTEE0SF'
FONT_B64_44 = 'FPQi8vOUFBNEFBT0FBRGciLDEwLjE5XSwiNSI6WzgsMTIsMSwzLCJmL3gwQUhRQWRBQi80R1I4QUI0QURnQU9BQjZRZkcvZyIsMT'
FONT_B64_45 = 'AuMTldLCI2IjpbOSwxMiwxLDMsIkIvZ0hRa2RBQXNBQSsvUS9TNDlBczhBdHNBdGRBc1BSMEMvUSIsMTAuMTldLCI3IjpbOCwxMi'
FONT_B64_46 = 'wxLDMsInYvOEFIZ0F0QUR3QWRBQ3dBT0FDMEFQQUI0QUxRQThBIiwxMC4xOV0sIjgiOls5LDEyLDEsMywiSC9RZUMwc0E0c0E0ZU'
FONT_B64_47 = 'MwSC9RZUMwc0FzNEFzOEFzZUM0SC9RIiwxMC4xOV0sIjkiOls5LDEyLDEsMywiSCtBZUh3c0E0NEE4NEE4OEE4ZUc4SCtzQUE0QU'
FONT_B64_48 = 'IwWkhnTDlBIiwxMC4xOV0sIiAiOlswLDAsMCwwLCIiXSwiLiI6WzMsMiwxLDEzLCJkZEE9Iiw1LjA5XSwiLCI6WzMsNCwxLDEzLC'
FONT_B64_49 = 'JlZWNvIiw1LjA5XSwiOyI6WzMsMTAsMSw3LCJlZUFBQUFlZWNvQT0iLDUuMzldLCI6IjpbMyw4LDEsNywiZWVBQUFBZWUiLDUuMz'
FONT_B64_50 = 'ldLCIhIjpbMiwxMiwyLDMsInU3dTd1d0M3Iiw2LjQyXSwiPyI6WzcsMTIsMSwzLCJiOUpDd0FkQUxRSGdIZ0N3QTRBT0FBQUE0QU'
FONT_B64_51 = '9BIiw4LjVdLCIoIjpbNCwxNCwxLDMsIkNoMHNOSFN3c0xDd2REZ3NIUW89Iiw2LjI1XSwiKSI6WzQsMTQsMSwzLCJzRFFzSFE0T0'
FONT_B64_52 = 'N3c09EaDBzTkxBPSIsNi4yNV0sIlsiOls0LDE0LDEsMywidnJDd3NMQ3dzTEN3c0xDd3NMND0iLDYuMjVdLCJdIjpbNCwxNCwxLD'
FONT_B64_53 = 'MsInZ3c0xDd3NMQ3dzTEN3c0xDNzg9Iiw2LjI1XSwiJyI6WzIsNCwxLDMsInU3cz0iLDQuNDFdLCJcIiI6WzUsNCwxLDMsInN1eT'
FONT_B64_54 = 'dMc3M9Iiw3LjM2XSwiLSI6WzUsMSwwLDEwLCJmOEE9Iiw1Ljc4XSwiKyI6WzExLDksMSw2LCJBRFFBQU5BQUEwQUFEUUIvLy9nQT'
FONT_B64_55 = 'BBQURRQUFOQUFBMEFBPT0iLDEzLjQxXSwiLyI6WzYsMTMsMCwzLCJBTkFjQW9BMEJ3Q2dEUUhBS0FOQWNBc0E0QUE9Iiw1LjM5XS'
FONT_B64_56 = 'wiPSI6WzExLDQsMSw4LCJmLy80QUFBQUFBQWYvLzQ9IiwxMy40MV0sIiUiOlsxNSwxMiwwLDMsIkg5QUtBT0xBY0FORFEwQU5EU3'
FONT_B64_57 = 'dBT0xIUUFIOUtBQUFBY0wwQUEwb3NBQ2cwTkFIUTBOQU9Bb3NBY0FMMCIsMTUuMl0sIiYiOlsxMSwxMiwxLDMsIkIvUUFlR0FDd0'
FONT_B64_58 = 'FBTEFBQWVBQUMrQUFkdUEzZ3VIT0F1NDhBdkI1RytCdjV1IiwxMi40OF0sIkAiOlsxNCwxNCwxLDQsIkFML2tBSGtHNEIwQUE0Tk'
FONT_B64_59 = 'MrMTJndFBTdERRZEgwY0EwZlJ3RFI5RFFkS29MVDJ3MEw3NEIwQUFBQjVCZEFBditRQT09IiwxNi4wXSwiIyI6WzEyLDExLDEsNC'
FONT_B64_60 = 'wiQUhEUUFLRFFBTkhBUC8vOUFzTkFBb2NBQTBjQS8vLzBDdzBBQ2h3QURTd0EiLDEzLjQxXSwiJCI6WzgsMTQsMSwzLCJBVUFCUU'
FONT_B64_61 = 'IvMGRabXhRTEZBUDVBRy9RRmVBVXVsbmkvMEFVQUJRQT09IiwxMC4xOV0sIl8iOlsxMCwxLC0xLDE4LCJmLy9RIiw4LjBdLCIqIj'
FONT_B64_62 = 'pbOCw4LDAsMywiQW9BQ2dHYVpHK1FiNUdhWkFvQUNnQT09Iiw4LjBdLCI8IjpbMTEsOSwxLDYsIkFBQm9BQi9nRytRTCtBQjlBQU'
FONT_B64_63 = 'MvZ0FBYjVBQUIvZ0FBYUE9PSIsMTMuNDFdLCI+IjpbMTEsOSwxLDYsIlpBQUIva0FBYjlBQUJ2a0FBZmdBYjVCdjBCL2tBR1FBQU'
FONT_B64_64 = 'E9PSIsMTMuNDFdLCJ8IjpbMiwxNiwyLDMsIjNkM2QzZDNkM2QwPSIsNS4zOV0sIlxcIjpbNiwxMywwLDMsIjRBc0FjQU5BS0FIQU'
FONT_B64_65 = 'RRQ2dCd0EwQW9BY0FOQT0iLDUuMzldLCJ+IjpbMTEsNCwxLDgsIkFBQUF2NUJtUnY1QUFBQT0iLDEzLjQxXSwiYCI6WzUsMywxLD'
FONT_B64_66 = 'IsImRBY0FvQT09Iiw4LjBdLCJeIjpbMTEsNCwxLDMsIkFMMEFDMzBBdEMwTEFDMD0iLDEzLjQxXSwiXHUyMDE0IjpbMTYsMSwwLD'
FONT_B64_67 = 'EwLCJmLy8vL1E9PSIsMTYuMF0sIlx1MjAxMyI6WzgsMSwwLDEwLCJmLzA9Iiw4LjBdLCJcdTIwMjIiOls2LDUsMiw3LCJMMGY4dj'
FONT_B64_68 = 'hmOEwwQT0iLDkuNDRdLCJcdTAwYjAiOls2LDUsMSwzLCJIMGRkWUtkZEw0QT0iLDguMF0sIlx1MDBhMyI6WzgsMTIsMSwzLCJBdm'
FONT_B64_69 = 'dMUmc0QURnQWRBQjBBdi9nZEFCMEFIUUFkQVAvLyIsMTAuMTldLCJcdTIwMTkiOlszLDQsMSwzLCJPT2RvIiw1LjA5XSwiXHUyMD'
FONT_B64_70 = 'E4IjpbMyw0LDEsMywiS05zcyIsNS4wOV0sIlx1MjAxYyI6WzYsNCwxLDMsIktHTk9zZHN0Iiw4LjNdLCJcdTIwMWQiOls2LDQsMS'
FONT_B64_71 = 'wzLCJPUE9QZE5vYyIsOC4zXSwiXHUwMGQ3IjpbMTAsOSwyLDUsIllBR0hnSGdlSGdCN2dBTHdBSHVBSGg0SGdIaGdBWUE9IiwxMy'
FONT_B64_72 = '40MV0sIlx1MjE5MiI6WzEzLDcsMCw3LCJBQUFrQUFBUEFBQUE4UC8vL2dBQUR3QUFEd0FBQWtBPSIsMTMuNDFdLCJcdTAwYjciOl'
FONT_B64_73 = 'szLDIsMSw4LCJkZEE9Iiw1LjA5XSwiXHUyMDI2IjpbMTQsMiwxLDEzLCJlQThDMTREd0xRPT0iLDE2LjBdLCJcdTI3MTMiOls5LD'
FONT_B64_74 = 'EwLDIsNCwiQUFBQUFkQUI0QUR3QUxRQWRBYzRBZndBUFFBRkFBQT0iLDEzLjQxXSwiXHUwMGU5IjpbOSwxMywwLDIsIkFCMEFEZ0'
FONT_B64_75 = 'FLQUFBQUJ2MEhrdExBT09BTFAvL09BQUxBQUhrYUJ2NEEiLDkuODRdLCJcdTAwZTgiOls5LDEzLDAsMiwiQjBBQWRBQUxBQUFBQn'
FONT_B64_76 = 'YwSGt0TEFPT0FMUC8vT0FBTEFBSGthQnY0QSIsOS44NF0sIlx1MDBlMCI6WzksMTMsMCwyLCJDd0FBb0FBTkFBQUFIL2dBQnNBQW'
FONT_B64_77 = 'RDLzlMUU5PQWRPQXRMUnRDK05BIiw5LjgxXSwiXHUwMGZjIjpbOCwxMiwxLDMsIkhYUWRkQUFBc0E2d0RyQU9zQTZ3RHJBT3NCND'
FONT_B64_78 = 'RiaC9lIiwxMC4xNF0sIlx1MDBmNiI6WzksMTIsMCwzLCJCMTBCMTBBQUFCL2tIaHNQQU9PQUxPQUxPQUxQQU9IaHNCL2siLDkuOF'
FONT_B64_79 = '0sIlx1MDBlNCI6WzksMTIsMCwzLCJDeXdDeXdBQUFIL2dBQnNBQWRDLzlMUU5PQWRPQXRMUnRDK04iLDkuODFdLCJcdTAwZGYiOl'
FONT_B64_80 = 's5LDEyLDEsMywiRytRT0N3Y0Iwc0xrc2RBc3NBc2VBc0wwc0I4c0Fkc0FzdC8wIiwxMC4wOF0sIlx1MDBlNyI6WzgsMTIsMCw2LC'
FONT_B64_81 = 'JCdmtlUml3QU9BQTRBRGdBTEFBZVJnYjVBRFFBS0FMMCIsOC44XSwiXHUwMGYxIjpbOCwxMiwxLDMsIkQxZ1l0QUFBc3ZpNUxiUU'
FONT_B64_82 = '9zQXF3QzdBTHNBdXdDN0FMIiwxMC4xNF0sIlx1MDBlMyI6WzksMTIsMCwzLCJCNDBEWGdBQUFIL2dBQnNBQWRDLzlMUU5PQWRPQX'
FONT_B64_83 = 'RMUnRDK04iLDkuODFdLCJcdTAwZTUiOls5LDE0LDAsMSwiQXZRQmlnQmlnQXZRQUFBSC9nQUJzQUFkQy85TFFOT0FkT0F0TFJ0Qy'
FONT_B64_84 = 'tOQT0iLDkuODFdfX0sIkJPTEQiOnsiYXNjZW50IjoxNSwiZGVzY2VudCI6NCwiZ2x5cGhzIjp7IkEiOlsxMywxMiwwLDMsIkFQOU'
FONT_B64_85 = 'FBSC9nQUMvOEFBL3ZRQWZuNEFMMC9BRDhMMEIvQitBdi8vd1AvLzlINEFmejlBRDkiLDEyLjM5XSwiQiI6WzExLDEyLDEsMywidi'
FONT_B64_86 = '81Qy8vOUw0UDR2Z3ZpK0M5TC8vZ3YvL1MrQi9MNEQ4dmdmeS8vK0wvL1EiLDEyLjJdLCJDIjpbMTEsMTIsMCwzLCJBYi9rSC8vaC'
FONT_B64_87 = '9nV0w0QUEvUUFIOEFBZndBQS9RQUMrQUFIK0JZSC8vZ0cvNSIsMTEuNzVdLCJEIjpbMTIsMTIsMSwzLCJ2LzVBdi8vZ3ZnZjR2Z0'
FONT_B64_88 = 'g4dmdEOXZnQzl2Z0M5dmdEOXZnSDh2Z2Y0di8vZ3YvNUEiLDEzLjI4XSwiRSI6WzksMTIsMSwzLCJ2Lyt2Lyt2Z0F2Z0F2Z0F2Lz'
FONT_B64_89 = 'l2Lzl2Z0F2Z0F2Z0F2Ly92Ly8iLDEwLjk0XSwiRiI6WzksMTIsMSwzLCJ2Lyt2Lyt2Z0F2Z0F2Z0F2Lzl2Lzl2Z0F2Z0F2Z0F2Z0'
FONT_B64_90 = 'F2Z0EiLDEwLjk0XSwiRyI6WzEyLDEyLDAsMywiQUwvNUIvLytIK1FhTDRBQVAwQUFmd0FBZndML1AwTC9MNEEvSCtBL0IvLy9BYi'
FONT_B64_91 = '81IiwxMy4xNF0sIkgiOlsxMSwxMiwxLDMsInZnRCsrQVA3NEEvdmdEKytBUDcvLy92Ly8rK0FQNzRBL3ZnRCsrQVA3NEEvIiwxMy'
FONT_B64_92 = '4zOV0sIkkiOls0LDEyLDEsMywidnI2K3ZyNit2cjYrdnI2KyIsNS45NV0sIkoiOls2LDE1LC0xLDMsIkMrQytDK0MrQytDK0MrQy'
FONT_B64_93 = 'tDK0MrQytDK0g5LzQvZ0E9Iiw1Ljk1XSwiSyI6WzEyLDEyLDEsMywidmdMOHZndnd2aS9BdnI4QXYvd0F2L0FBdi9nQXYvNEF2bi'
FONT_B64_94 = 'tBdmgvZ3ZnZjB2Z0g5IiwxMi40MV0sIkwiOls5LDEyLDEsMywidmdBdmdBdmdBdmdBdmdBdmdBdmdBdmdBdmdBdmdBdi8vdi8vIi'
FONT_B64_95 = 'wxMC4yXSwiTSI6WzE0LDEyLDEsMywidjRBdjYvd0Qvci9RZit2K0QvNis4ZnZyMzY1K3ZYL1g2OVA4ZnIwdmgrdlI5SDY5QUFmcj'
FONT_B64_96 = 'BBQisiLDE1LjkyXSwiTiI6WzExLDEyLDEsMywidndEKy9nUDcvUS92K0QrKzlQNzM0L3ZYMys5UHY3MGYvdlF2KzlCLzcwQy8iLD'
FONT_B64_97 = 'EzLjM5XSwiTyI6WzEzLDEyLDAsMywiQWIvZ0F2Ly9RZjBMOFA0QS9UOEFMNS9BQi9md0FmejhBTDQvZ0Q5SDlDL0F2Ly9RQnYrQS'
FONT_B64_98 = 'IsMTMuNjFdLCJQIjpbMTEsMTIsMSwzLCJ2LzVDLy85TDRMOHZnUHkrQS9MNEw4di8vUy8va0w0QUF2Z0FDK0FBTDRBQSIsMTEuNz'
FONT_B64_99 = 'NdLCJRIjpbMTMsMTQsMCwzLCJBYi9nQXYvL1FmMEw4UDRBL1Q4QUw1L0FCL2Z3QWZqOEFMNC9nRDlIOUMvQXYvL1FCdi9BQUFINE'
FONT_B64_100 = 'FBQXZRQT09IiwxMy42MV0sIlIiOlsxMSwxMiwxLDMsInYvNUMvLzlMNFA0dmd2aStEOUwvL1F2LzlDK0w4TDRMNHZnZnkrQS9iNE'
FONT_B64_101 = 'IvIiwxMi4zM10sIlMiOlsxMCwxMiwxLDMsIkcvNUgvL2k5Qm8vQUFMNVFCLy9nSC8vQUd2MEFDOXBCL2YvL2h2L2ciLDExLjUzXS'
FONT_B64_102 = 'wiVCI6WzExLDEyLDAsMywiLy8vLy8vL3dEOEFBUHdBQS9BQUQ4QUFQd0FBL0FBRDhBQVB3QUEvQUFEOEEiLDEwLjkyXSwiVSI6Wz'
FONT_B64_103 = 'ExLDEyLDEsMywidmdMNitBdnI0Qyt2Z0w2K0F2cjRDK3ZnTDYrQXZuNEM5ZjBmMHYvK0FmL1EiLDEzLjBdLCJWIjpbMTMsMTIsMC'
FONT_B64_104 = 'wzLCIvUUEvWDRBZncvQUwwTDBEOEIrQitBUHd2UUM5UHdBZm40QUQvOUFBdi9BQUgvZ0FBLzBBIiwxMi4zOV0sIlciOlsxOCwxMi'
FONT_B64_105 = 'wwLDMsImZnUDBEOGZnUDREOFB3ZjhINEwwdThMMEwwdTlQd0g0OXVQd0Q4OGZmZ0QrOFB2Z0MvNFAvUUIvMEwvQUEvd0gvQUEvd0'
FONT_B64_106 = 'grQSIsMTcuNjZdLCJYIjpbMTIsMTIsMCwzLCJmd0MrTDRIOEQ5UDBCL3ZnQXYvQUFQOUFBUDlBQXYvQUIvdmdEOVAwTDRIOGZ3Qy'
FONT_B64_107 = 'siLDEyLjM0XSwiWSI6WzEzLDEyLC0xLDMsIlA0QS9SL0F2d0w0ZjBBL2I0QUgvOEFBdjlBQUQrQUFBdlFBQUwwQUFDOUFBQXZRQU'
FONT_B64_108 = 'FMMEEiLDExLjU5XSwiWiI6WzExLDEyLDAsMywiUC8vNC8vL2dBSDlBQi9nQVA0QUMvQUF2MEFIOUFCL2dBUDhBQi8vLzMvLy8iLD'
FONT_B64_109 = 'ExLjYxXSwiYSI6WzEwLDksMCw2LCJMLzVDLy93QUM5Qy8vai8vNS9CK2ZoL2ovLzRiNitBPSIsMTAuOF0sImIiOlsxMCwxMiwxLD'
FONT_B64_110 = 'MsInZRQUwwQUM5QUF2YjRMLy95L0Q5dlFmcjBINjlCK3Z3L2IvL3k5L2ciLDExLjQ1XSwiYyI6WzksOSwwLDYsIkJ2NEgvOVA0Rm'
FONT_B64_111 = 'Z3QWZnQWZ3QVA0RkgvOUJ2NEEiLDkuNDhdLCJkIjpbMTEsMTIsMCwzLCJBQUx3QUF2QUFDOEIvcndmLy9EOUg4ZndQeCtBdkg4RD'
FONT_B64_112 = 'hQMGZ3Zi8vQWY2OCIsMTEuNDVdLCJlIjpbMTEsOSwwLDYsIkJ2NUFmLzlEOUg4Zi8veC8vL0g0QUFQMEdnZi8rQWIvZ0E9PSIsMT'
FONT_B64_113 = 'AuODZdLCJmIjpbOCwxMiwwLDMsIkIvd1AvQitBdi95Ly9CK0FINEFmZ0IrQUg0QWZnQitBIiw2Ljk3XSwiZyI6WzExLDEyLDAsNi'
FONT_B64_114 = 'wiQi9yd2YvL0Q5TDhmd1B4K0F2SDhEOFAwdndmLy9BZjc4R1Fmd2YvOUFmK1EiLDExLjQ1XSwiaCI6WzEwLDEyLDEsMywidlFBTD'
FONT_B64_115 = 'BBQzlBQXZiNEwvL2kvWDh2UXZMMEwyOUM5dlF2YjBMMjlDOSIsMTEuMzldLCJpIjpbNCwxMiwxLDMsInZiMEF2YjI5dmIyOXZiMj'
FONT_B64_116 = 'kiLDUuNDhdLCJqIjpbNiwxNSwtMSwzLCJDOUM5QUFDOUM5QzlDOUM5QzlDOUM5QzhEOHY0dmdBPSIsNS40OF0sImsiOlsxMCwxMi'
FONT_B64_117 = 'wxLDMsInZRQUwwQUM5QUF2Ui9iMS9TOS9Rdi9BTC9nQy8rQXZiNEwwL2k5RCsiLDEwLjY0XSwibCI6WzQsMTIsMSwzLCJ2YjI5dm'
FONT_B64_118 = 'IyOXZiMjl2YjI5Iiw1LjQ4XSwibSI6WzE1LDksMSw2LCJ2ZjR2MHYvLy84dngvaTl2US9COXZRL0I5dlEvQjl2US9COXZRL0I5dl'
FONT_B64_119 = 'EvQjlBPT0iLDE2LjY3XSwibiI6WzEwLDksMSw2LCJ2YjRMLy9pL1g4dlF2TDBMMjlDOXZRdmIwTDI5QzlBPSIsMTEuMzldLCJvIj'
FONT_B64_120 = 'pbMTEsOSwwLDYsIkJ2NUFmLzlEOUg4ZndQMStBdlg4RDlQMGZ3Zi85QWIrUUE9PSIsMTEuMF0sInAiOlsxMCwxMiwxLDYsInZiNE'
FONT_B64_121 = 'wvL3kvRDl2UWZyMEg2OUIrdncvYi8veTkvZ3ZRQUwwQUM5QUEiLDExLjQ1XSwicSI6WzExLDEyLDAsNiwiQi9yd2YvL0Q5SDhmd1'
FONT_B64_122 = 'B4K0F2SDhEOFAwZndmLy9BZjY4QUFMd0FBdkFBQzgiLDExLjQ1XSwiciI6WzcsOSwxLDYsInZiNzcrL1F2UUwwQzlBdlFMMEM5QU'
FONT_B64_123 = 'E9PSIsNy44OV0sInMiOls5LDksMCw2LCJHL2tQLzlQZ1pQMUFILzRBRytOUitQLytHLzRBIiw5LjUzXSwidCI6WzgsMTEsMCw0LC'
FONT_B64_124 = 'JIMEFmUVAvOS8vMGZRQjlBSDBBZlFCK0FIL3dIL0E9PSIsNy42Nl0sInUiOlsxMCw5LDEsNiwiL0EvUHdQejhEOC9BL1B3UHk4RD'
FONT_B64_125 = 'h2aS9ILy93Zjc4QT0iLDExLjM5XSwidiI6WzExLDksMCw2LCJ2UVB4K0IrRDhMMEgwL0FQbjRBdnZBQi80QUQvUUFMOEFBPT0iLD'
FONT_B64_126 = 'EwLjQ0XSwidyI6WzE1LDksMCw2LCJmUStDOFBoL0Q4UHgvVDRMeTdYMEgzM3J3RDd6L3dEL2kvZ0MvUy9RQi9CL0FBPT0iLDE0Lj'
FONT_B64_127 = 'c4XSwieCI6WzExLDksMCw2LCJmZ2ZndlQ4QS8vUUIvMEFDL0FBZitBRCs5QXZUOEg0SDRBPT0iLDEwLjMzXSwieSI6WzExLDEyLD'
FONT_B64_128 = 'AsNiwidlFQeCtCK0M4TDBIMC9BUG4wQXZ2QUEvNEFDL1FBSDhBQWZRQWY4QUIrUUEiLDEwLjQ0XSwieiI6WzksOSwwLDYsIlAvK1'
FONT_B64_129 = 'AvK0FIOUFmMEEvUUQ5QVAwQWYvK2YvK0EiLDkuMzFdLCIwIjpbMTEsMTIsMCwzLCJBdjRBUC84QytINFB3UHcvQXZYOEM5ZndMMC'
FONT_B64_130 = '9BdlQ4RDhMNHZnUC84QUwrQSIsMTEuMTRdLCIxIjpbMTAsMTIsMSwzLCJHL1FILzBCMjlBQXZRQUwwQUM5QUF2UUFMMEFDOUFBdl'
FONT_B64_131 = 'FILy94Ly84IiwxMS4xNF0sIjIiOls5LDEyLDEsMywiTC9ndi84cEgrQUIrQUMrQUg4QWYwQi9RSDlBZjBBdi8vdi8vIiwxMS4xNF'
FONT_B64_132 = '0sIjMiOls5LDEyLDEsMywiSC9rZi85WkMrQUM5RC8wRC84QUgrQUIvQUIvbEgrLy84Yi9nIiwxMS4xNF0sIjQiOlsxMSwxMiwwLD'
FONT_B64_133 = 'MsIkFEK0FBdjRBSC9nQSsrQUx6NEI5UGdQZytCOEQ0SC8vOWYvLzBBRDRBQVBnIiwxMS4xNF0sIjUiOls5LDEyLDEsMywiZi85Zi'
FONT_B64_134 = '85ZkFBZkFBZi9rZi85WkcvQUEvQUEvcEcrLy85TC9rIiwxMS4xNF0sIjYiOlsxMCwxMiwxLDMsIkJ2NEIvL2gvUm92UUFQNzlELy'
FONT_B64_135 = '80L2gvUDBMMjlDOWZoL0MvL1FMK1EiLDExLjE0XSwiNyI6WzksMTIsMSwzLCIvLy8vLy9BQytBRDhBSDRBUDBBZndBdlFBL0FDOU'
FONT_B64_136 = 'FEOEFINEEiLDExLjE0XSwiOCI6WzEwLDEyLDEsMywiSC80TC8vaTlIOHZSK0MvK0F2L2d2UitQd1B6OEQ4L1IvSC8vZ2IvUSIsMT'
FONT_B64_137 = 'EuMTRdLCI5IjpbMTEsMTIsMCwzLCJCdjRBZi84RDlMNFB3ZngvQi9EOUw4TC8vd0grL0FBSDRHUi9RZi80QXY1QSIsMTEuMTRdLC'
FONT_B64_138 = 'IgIjpbMCwwLDAsMCwiIl0sIi4iOls0LDMsMSwxMiwiZm41KyIsNi4wOF0sIiwiOls1LDUsMCwxMiwiSDRmaTlMZzhBQT09Iiw2Lj'
FONT_B64_139 = 'A4XSwiOyI6WzQsMTEsMSw2LCJmbjUrQUFBQWZuNTl1UEE9Iiw2LjQxXSwiOiI6WzQsOSwxLDYsImZuNStBQUFBZm41KyIsNi40MV'
FONT_B64_140 = '0sIiEiOls0LDEyLDIsMywiL1B6OC9MeTh2SGdBL1B6OCIsNy4zXSwiPyI6WzgsMTIsMSwzLCJiK0QvL0pEOUFMMEIvQWYwRDlBZm'
FONT_B64_141 = 'dBQUFINEFmZ0IrQSIsOS4yOF0sIigiOls1LDE0LDEsMywiQzhmUzhQaDlMMHZDOEwwZlErQzhIMEx3Iiw3LjMxXSwiKSI6WzUsMT'
FONT_B64_142 = 'QsMSwzLCJ2QStDOEgwUGcvRDhQdy9ENGZTOFBpOEEiLDcuMzFdLCJbIjpbNiwxNCwxLDMsInY5djl2QXZBdkF2QXZBdkF2QXZBdk'
FONT_B64_143 = 'F2QXY5djkiLDcuMzFdLCJdIjpbNSwxNCwxLDMsIi8vL3d2QzhMd3ZDOEx3dkM4THd2Ly8vdyIsNy4zMV0sIiciOlszLDQsMSwzLC'
FONT_B64_144 = 'J0dHR0Iiw0LjkxXSwiXCIiOls2LDQsMSwzLCJ0UHRQdFB0UCIsOC4zNF0sIi0iOls2LDIsMCw5LCJmL2YvIiw2LjY0XSwiKyI6Wz'
FONT_B64_145 = 'ExLDEwLDEsNSwiQUhnQUFlQUFCNEFBSGdCLy8vbi8vK0FIZ0FBZUFBQjRBQUhnQUE9PSIsMTMuNDFdLCIvIjpbNiwxMywwLDMsIk'
FONT_B64_146 = 'FPQWRBc0E0QjBDd0R3SGdMUVBBZUF0QThBQT0iLDUuODRdLCI9IjpbMTEsNiwxLDcsImYvLzUvLy9nQUFBQUFBQi8vL24vLytBPS'
FONT_B64_147 = 'IsMTMuNDFdLCIlIjpbMTYsMTIsMCwzLCJIK0FMUUh5MEhnQjRlQ3dBZUhoMEFIeTA4QUFmNHRBQUFBZUw5QUFQSGowQUhTMHVBRH'
FONT_B64_148 = 'd0TGdDMEhqMEI0QXYwIiwxNi4wM10sIiYiOlsxNCwxMiwwLDMsIkFMOUFBRC85QUFmaGtBQitBQUFEOUFBQXY5RDRMNzlQZy9IKz'
FONT_B64_149 = 'lEOEgvZ1A0TDlBZi8vOEFiK2I4IiwxMy45NV0sIkAiOlsxNCwxNCwxLDMsIkFML2tBSDBHNEI0QUI0T0MrMjJ3dGZUdURndEw0ZU'
FONT_B64_150 = 'Mwdmg0TFMrRGd0T3NMWDJ3NEw3NEIwQUFBQjVCZEFBditRQT09IiwxNi4wXSwiIyI6WzEyLDEyLDEsMywiQVBEd0FQSGdBZUxRUC'
FONT_B64_151 = '8vOVAvLzlBOGVBQjRkQS8vLzAvLy8wRHc0QURoMEFIUzBBIiwxMy40MV0sIiQiOlsxMCwxNCwxLDMsIkFOQUFEUUFiK1FmLzlMM1'
FONT_B64_152 = 'dTOTBBZi9rQnYvZ0EyOHBOdkwvL2d2L2dBTkFBRFFBPSIsMTEuMTRdLCJfIjpbOCwxLDAsMTgsIi8vOD0iLDguMF0sIioiOls4LD'
FONT_B64_153 = 'csMCwzLCJBc0JteW4vOUMvQnYvV2JLQXNBPSIsOC4zOF0sIjwiOlsxMSw5LDEsNSwiQUFCb0FHL2dIL2tiK1FCL1FBRy9rQUFmK1'
FONT_B64_154 = 'FBRy9nQUFhQT09IiwxMy40MV0sIj4iOlsxMSw5LDEsNSwiWkFBQi9rQUJ2K1FBRy8wQUF2Z0J2OUcvNUIva0FHUUFBQT09IiwxMy'
FONT_B64_155 = '40MV0sInwiOlsyLDE2LDIsMywiLy8vLy8vLy8vLzg9Iiw1Ljg0XSwiXFwiOls2LDEzLDAsMywiOEF0QWVBUEFMUUhnRHdDd0IwQT'
FONT_B64_156 = 'RBc0FkQU9BPSIsNS44NF0sIn4iOlsxMSw1LDEsOCwiQUFBQWY1Qm4vLytaRy9nQUFBQT0iLDEzLjQxXSwiYCI6WzYsMywwLDIsIl'
FONT_B64_157 = 'BRRHdBOEE9Iiw4LjBdLCJeIjpbMTEsNCwxLDMsIkFMMEFELzBBK0gwUFFDMD0iLDEzLjQxXSwiXHUyMDE0IjpbMTYsMiwwLDksIm'
FONT_B64_158 = 'YvLy8vWC8vLy8wPSIsMTYuMF0sIlx1MjAxMyI6WzgsMiwwLDksImYvMS8vUT09Iiw4LjBdLCJcdTIwMjIiOls2LDYsMiw2LCJING'
FONT_B64_159 = 'Yrdi92L2YrSDQiLDEwLjIzXSwiXHUwMGIwIjpbNiw1LDEsMywiTDRkZG9LZGRMNEE9Iiw4LjBdLCJcdTAwYTMiOlsxMCwxMiwwLD'
FONT_B64_160 = 'MsIkFMK1FMLzREOUdCK0FBZmdBLy80UC8rQWZnQUg0QUIrQUQvLzgvLy8iLDExLjE0XSwiXHUyMDE5IjpbNCw1LDEsMywiZm41OX'
FONT_B64_161 = 'VQQT0iLDYuMDhdLCJcdTIwMTgiOls1LDUsMSwzLCJEd3VIMGZSOUFBPT0iLDYuMDhdLCJcdTIwMWMiOls4LDUsMSwzLCJEdzh1TG'
FONT_B64_162 = '4xOWZYMTlmUT09IiwxMC41Ml0sIlx1MjAxZCI6WzgsNSwxLDMsIkx6OHZQejQrUFh4NHRBPT0iLDEwLjUyXSwiXHUwMGQ3IjpbMT'
FONT_B64_163 = 'AsOSwyLDUsIllBS0x3TDB2TDBDLzBBUDBBTC9RTHk5THdMMWdBb0E9IiwxMy40MV0sIlx1MjE5MiI6WzEzLDgsMCw2LCJBQUFnQU'
FONT_B64_164 = 'FBZkFBQUM4UC8vL2ovLy80QUFDOEFBQjhBQUFJQT0iLDEzLjQxXSwiXHUwMGI3IjpbNCwzLDEsOCwiZm41KyIsNi4wOF0sIlx1Mj'
FONT_B64_165 = 'AyNiI6WzE0LDMsMSwxMiwidkI5RDY4SDBQcndmUStBPSIsMTYuMF0sIlx1MjcxMyI6WzksMTAsMiw0LCJBQUFBQWRBQjRBRHdBTF'
FONT_B64_166 = 'FBZEFjNEFmd0FQUUFGQUFBPSIsMTMuNDFdLCJcdTAwZTkiOlsxMSwxMywwLDIsIkFBdUFBSGdBQjRBQUFBQUcva0IvLzBQMGZ4Ly'
FONT_B64_167 = '8vSC8vOGZnQUEvUWFCLy80QnYrQSIsMTAuODZdLCJcdTAwZTgiOlsxMSwxMywwLDIsIkI4QUFCOEFBQjRBQUFBQUcva0IvLzBQMG'
FONT_B64_168 = 'Z4Ly8vSC8vOGZnQUEvUWFCLy80QnYrQSIsMTAuODZdLCJcdTAwZTAiOlsxMCwxMywwLDIsIkI4QUFIZ0FBZEFBQUFDLytRdi84QU'
FONT_B64_169 = 'F2UXYvNC8vK2Z3Zm40ZjQvLytHK3ZnIiwxMC44XSwiXHUwMGZjIjpbMTAsMTIsMSwzLCJEeTBBOHRBQUFBL0EvUHdQejhEOC9BL1'
FONT_B64_170 = 'B3UHk4RDh2aS9ILy93Zjc4IiwxMS4zOV0sIlx1MDBmNiI6WzExLDEyLDAsMywiQTg4QUR6d0FBQUFCdjVBZi85RDlIOGZ3UDErQX'
FONT_B64_171 = 'ZYOEQ5UDBmd2YvOUFiK1EiLDExLjBdLCJcdTAwZTQiOlsxMCwxMiwwLDMsIkE4OEFQUEFBQUFMLzVDLy93QUM5Qy8vai8vNS9CK2'
FONT_B64_172 = 'ZoL2ovLzRiNisiLDEwLjhdLCJcdTAwZGYiOlsxMCwxMiwxLDMsIkcva0gvL1MrSDR2UitMMjlDOStBdmY0TDEvMjlDK3ZRZjczLz'
FONT_B64_173 = 'Y5LzQiLDExLjUyXSwiXHUwMGU3IjpbOSwxMiwwLDYsIkJ2NEgvOVA0RmZ3QWZnQWZ3QVA0RkgvOUJ2NEFDZ0FCd0F2ZyIsOS40OF'
FONT_B64_174 = '0sIlx1MDBmMSI6WzEwLDEzLDEsMiwiQjlvQXY5QU5mQUFBQUwyK0MvLzR2MS9MMEx5OUM5dlF2YjBMMjlDOXZRdlEiLDExLjM5XS'
FONT_B64_175 = 'wiXHUwMGUzIjpbMTAsMTMsMCwyLCJBdU5BUC9BSExnQUFBQy8rUXYvOEFBdlF2LzQvLytmd2ZuNGY0Ly8rRyt2ZyIsMTAuOF0sIl'
FONT_B64_176 = 'x1MDBlNSI6WzEwLDE0LDAsMSwiQVBnQUtLQUNpZ0FQZ0FBQUF2L2tMLy9BQUwwTC8rUC8vbjhINStIK1AvL2h2cjQ9IiwxMC44XX'
FONT_B64_177 = '19fX0='
FONT_B64 = 'eyJzaXplIjoxNiwiZm9udHMiOnsiUkVHIjp7ImFzY2VudCI6MTUsImRlc2NlbnQiOjQsIm' + FONT_B64_0 + FONT_B64_1 + FONT_B64_2 + FONT_B64_3 + FONT_B64_4 + FONT_B64_5 + FONT_B64_6 + FONT_B64_7 + FONT_B64_8 + FONT_B64_9 + FONT_B64_10 + FONT_B64_11 + FONT_B64_12 + FONT_B64_13 + FONT_B64_14 + FONT_B64_15 + FONT_B64_16 + FONT_B64_17 + FONT_B64_18 + FONT_B64_19 + FONT_B64_20 + FONT_B64_21 + FONT_B64_22 + FONT_B64_23 + FONT_B64_24 + FONT_B64_25 + FONT_B64_26 + FONT_B64_27 + FONT_B64_28 + FONT_B64_29 + FONT_B64_30 + FONT_B64_31 + FONT_B64_32 + FONT_B64_33 + FONT_B64_34 + FONT_B64_35 + FONT_B64_36 + FONT_B64_37 + FONT_B64_38 + FONT_B64_39 + FONT_B64_40 + FONT_B64_41 + FONT_B64_42 + FONT_B64_43 + FONT_B64_44 + FONT_B64_45 + FONT_B64_46 + FONT_B64_47 + FONT_B64_48 + FONT_B64_49 + FONT_B64_50 + FONT_B64_51 + FONT_B64_52 + FONT_B64_53 + FONT_B64_54 + FONT_B64_55 + FONT_B64_56 + FONT_B64_57 + FONT_B64_58 + FONT_B64_59 + FONT_B64_60 + FONT_B64_61 + FONT_B64_62 + FONT_B64_63 + FONT_B64_64 + FONT_B64_65 + FONT_B64_66 + FONT_B64_67 + FONT_B64_68 + FONT_B64_69 + FONT_B64_70 + FONT_B64_71 + FONT_B64_72 + FONT_B64_73 + FONT_B64_74 + FONT_B64_75 + FONT_B64_76 + FONT_B64_77 + FONT_B64_78 + FONT_B64_79 + FONT_B64_80 + FONT_B64_81 + FONT_B64_82 + FONT_B64_83 + FONT_B64_84 + FONT_B64_85 + FONT_B64_86 + FONT_B64_87 + FONT_B64_88 + FONT_B64_89 + FONT_B64_90 + FONT_B64_91 + FONT_B64_92 + FONT_B64_93 + FONT_B64_94 + FONT_B64_95 + FONT_B64_96 + FONT_B64_97 + FONT_B64_98 + FONT_B64_99 + FONT_B64_100 + FONT_B64_101 + FONT_B64_102 + FONT_B64_103 + FONT_B64_104 + FONT_B64_105 + FONT_B64_106 + FONT_B64_107 + FONT_B64_108 + FONT_B64_109 + FONT_B64_110 + FONT_B64_111 + FONT_B64_112 + FONT_B64_113 + FONT_B64_114 + FONT_B64_115 + FONT_B64_116 + FONT_B64_117 + FONT_B64_118 + FONT_B64_119 + FONT_B64_120 + FONT_B64_121 + FONT_B64_122 + FONT_B64_123 + FONT_B64_124 + FONT_B64_125 + FONT_B64_126 + FONT_B64_127 + FONT_B64_128 + FONT_B64_129 + FONT_B64_130 + FONT_B64_131 + FONT_B64_132 + FONT_B64_133 + FONT_B64_134 + FONT_B64_135 + FONT_B64_136 + FONT_B64_137 + FONT_B64_138 + FONT_B64_139 + FONT_B64_140 + FONT_B64_141 + FONT_B64_142 + FONT_B64_143 + FONT_B64_144 + FONT_B64_145 + FONT_B64_146 + FONT_B64_147 + FONT_B64_148 + FONT_B64_149 + FONT_B64_150 + FONT_B64_151 + FONT_B64_152 + FONT_B64_153 + FONT_B64_154 + FONT_B64_155 + FONT_B64_156 + FONT_B64_157 + FONT_B64_158 + FONT_B64_159 + FONT_B64_160 + FONT_B64_161 + FONT_B64_162 + FONT_B64_163 + FONT_B64_164 + FONT_B64_165 + FONT_B64_166 + FONT_B64_167 + FONT_B64_168 + FONT_B64_169 + FONT_B64_170 + FONT_B64_171 + FONT_B64_172 + FONT_B64_173 + FONT_B64_174 + FONT_B64_175 + FONT_B64_176 + FONT_B64_177
DATA = _json.loads(base64.b64decode(FONT_B64).decode())

W = 1024
H = 1024

CREAM = (247, 241, 222)
PAPER = (252, 248, 236)
INK = (26, 26, 26)
RED = (176, 30, 30)
NAVY = (31, 58, 95)
TEAL = (15, 107, 92)
GOLD = (200, 147, 10)
GREY = (90, 86, 76)
LIGHT_LINE = (205, 196, 168)
SEA = (168, 205, 224)
SKY = (190, 216, 235)
WHITE = (255, 255, 255)
DARK = (20, 20, 20)


class Canvas:
    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(bg[0] for _ in range(w * h))
        self.px = bytearray(w * h * 3)
        for i in range(w * h):
            self.px[3 * i] = bg[0]
            self.px[3 * i + 1] = bg[1]
            self.px[3 * i + 2] = bg[2]

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i] = c[0]
            self.px[i + 1] = c[1]
            self.px[i + 2] = c[2]

    def blend(self, x, y, c, a):
        """Blend colour c over pixel (x, y) with alpha a in 0..255."""
        if 0 <= x < self.w and 0 <= y < self.h and a > 0:
            i = (y * self.w + x) * 3
            if a >= 255:
                self.px[i] = c[0]
                self.px[i + 1] = c[1]
                self.px[i + 2] = c[2]
            else:
                self.px[i] = (c[0] * a + self.px[i] * (255 - a)) // 255
                self.px[i + 1] = (c[1] * a + self.px[i + 1] * (255 - a)) // 255
                self.px[i + 2] = (c[2] * a + self.px[i + 2] * (255 - a)) // 255

    def fill_rect(self, x, y, w, h, c):
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(self.w, x + w)
        y1 = min(self.h, y + h)
        for yy in range(y0, y1):
            base = (yy * self.w + x0) * 3
            for xx in range(x0, x1):
                i = base + (xx - x0) * 3
                self.px[i] = c[0]
                self.px[i + 1] = c[1]
                self.px[i + 2] = c[2]

    def rect(self, x, y, w, h, c, t=1):
        self.fill_rect(x, y, w, t, c)
        self.fill_rect(x, y + h - t, w, t, c)
        self.fill_rect(x, y, t, h, c)
        self.fill_rect(x + w - t, y, t, h, c)

    def hline(self, x, y, w, c, t=1):
        self.fill_rect(x, y, w, t, c)

    def vline(self, x, y, h, c, t=1):
        self.fill_rect(x, y, t, h, c)

    def line(self, x0, y0, x1, y1, c):
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.set(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, c):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                    self.set(xx, yy, c)

    def ring(self, cx, cy, r, c, t=2):
        for yy in range(cy - r - t, cy + r + t + 1):
            for xx in range(cx - r - t, cx + r + t + 1):
                d2 = (xx - cx) ** 2 + (yy - cy) ** 2
                if (r - t) ** 2 <= d2 <= (r + t) ** 2:
                    self.set(xx, yy, c)

    def triangle(self, x0, y0, x1, y1, x2, y2, c):
        xs = [x0, x1, x2]
        ys = [y0, y1, y2]
        ymin = max(0, min(ys))
        ymax = min(self.h - 1, max(ys))
        for yy in range(ymin, ymax + 1):
            nodes = []
            for i in range(3):
                ax, ay = xs[i], ys[i]
                bx, by = xs[(i + 1) % 3], ys[(i + 1) % 3]
                if (ay <= yy < by) or (by <= yy < ay):
                    nodes.append(ax + (yy - ay) * (bx - ax) / (by - ay))
            nodes.sort()
            for k in range(0, len(nodes) - 1, 2):
                for xx in range(int(nodes[k]), int(nodes[k + 1]) + 1):
                    self.set(xx, yy, c)

    def polygon(self, pts, c):
        ys = [p[1] for p in pts]
        ymin = max(0, min(ys))
        ymax = min(self.h - 1, max(ys))
        n = len(pts)
        for yy in range(ymin, ymax + 1):
            nodes = []
            for i in range(n):
                ax, ay = pts[i]
                bx, by = pts[(i + 1) % n]
                if (ay <= yy < by) or (by <= yy < ay):
                    nodes.append(ax + (yy - ay) * (bx - ax) / (by - ay))
            nodes.sort()
            for k in range(0, len(nodes) - 1, 2):
                for xx in range(int(nodes[k]), int(nodes[k + 1]) + 1):
                    self.set(xx, yy, c)


# ---------------------------------------------------------------- font

def _glyph(font, ch):
    g = DATA["fonts"][font]["glyphs"].get(ch)
    if g is None:
        g = DATA["fonts"][font]["glyphs"].get("?", [0, 0, 0, 0, "", 5.0])
    if len(g) < 6:
        # Blank glyphs (e.g. the space, which has no ink and so no box)
        # were stored without an advance; give them a real one.
        g = [g[0], g[1], g[2], g[3], g[4], 5.0]
    return g


def text_width(s, font="REG", scale=1):
    total = 0.0
    for ch in s:
        total += _glyph(font, ch)[5]
    return int(total * scale)


def draw_text(cv, x, y, s, color, font="REG", scale=1):
    """Draw text with its top at y. Returns the x after the last glyph."""
    cx = x
    ascent = DATA["fonts"][font]["ascent"]
    for ch in s:
        w, h, ox, oy, b64, adv = _glyph(font, ch)
        if w and h and b64:
            raw = base64.b64decode(b64)
            for row in range(h):
                for col in range(w):
                    byte = raw[(row * w + col) // 4]
                    val = (byte >> (6 - 2 * ((row * w + col) % 4))) & 3
                    if val:
                        a = val * 85
                        for sy in range(scale):
                            for sx in range(scale):
                                cv.blend(
                                    cx + (ox + col) * scale + sx,
                                    y + (oy + row) * scale + sy,
                                    color,
                                    a,
                                )
        cx += int(adv * scale)
    return cx


def draw_text_centred(cv, cx, y, s, color, font="REG", scale=1):
    draw_text(cv, cx - text_width(s, font, scale) // 2, y, s, color, font, scale)


def wrap_text(s, font, scale, max_w):
    words = s.split(" ")
    lines = []
    cur = ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_width(trial, font, scale) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(cv, x, y, s, color, font, scale, max_w, leading):
    lines = wrap_text(s, font, scale, max_w)
    for i, line in enumerate(lines):
        draw_text(cv, x, y + i * leading, line, color, font, scale)
    return len(lines)


# ---------------------------------------------------------------- png

def write_png(cv, path):
    raw = bytearray()
    stride = cv.w * 3
    for y in range(cv.h):
        raw.append(0)
        raw += cv.px[y * stride:(y + 1) * stride]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(typ, data):
        out = struct.pack(">I", len(data)) + typ + data
        out += struct.pack(">I", binascii.crc32(typ + data) & 0xFFFFFFFF)
        return out

    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", ihdr)
    png += chunk(b"IDAT", comp)
    png += chunk(b"IEND", b"")
    with open(path, "wb") as fh:
        fh.write(png)
    return len(png)

# ---------------------------------------------------------------- content
# Every item happened, or was first reported, on Sunday 6 December 2026.
# Figures below were checked against live reporting the same day; where a
# figure is a claim or a partial count, the chip says so (CLAIM / REPORTED).

HERO = [
    {
        "num": 1, "kicker": "STRAIT OF HORMUZ", "chip": "CLAIM",
        "head": "Five tankers ablaze in the Strait",
        "detail": "IRGC claims blasts; hits reported off Fujairah.",
        "source": "Reuters",
    },
    {
        "num": 2, "kicker": "GAZA", "chip": "OFFICIAL",
        "head": "Israel says Hamas military chief killed",
        "detail": "Israel announcement; rain floods Gaza tents.",
        "source": "IDF",
    },
    {
        "num": 3, "kicker": "THE GAMBIA", "chip": "REPORTED",
        "head": "Barrow leads the marble count",
        "detail": "Half the vote counted; no winner yet.",
        "source": "IEC Gambia",
    },
    {
        "num": 4, "kicker": "ISRAEL", "chip": "SCHEDULED",
        "head": "Eisenkot's midnight deadline",
        "detail": "Must present a government or seek more time.",
        "source": "NYT",
    },
]

NUMBERS = [
    ("5", "tankers ablaze off Hormuz, IRGC claim"),
    ("12", "killed in Russian strikes on Ukraine"),
    ("62+", "dead in Papua riots; 11,100 flee"),
    ("50", "seats for Congress in Ladakh"),
    ("1.5M", "under-16 accounts removed by Meta"),
    ("123", "drones in a Russian assault"),
]

TIMELINE = [
    ("02:43", "Gambia: Barrow leads, 8 of 53 in"),
    ("03:40", "Azores floods: 5 hurt, dozens flee"),
    ("04:35", "Tremor reported near Kuji, Japan"),
    ("10:43", "Abu Dhabi to host F1 until 2040"),
    ("13:00", "UK snooker final begins in York"),
    ("14:56", "Gambia count 89.6% in, Barrow ahead"),
]

# Map pins 1-14 (hero + lead stories). Positions are (x, y) on the map panel.
PINS = [
    (1, 458, 584, "Hormuz"), (2, 398, 592, "Gaza"), (3, 330, 608, "Gambia"),
    (4, 414, 576, "Israel"), (5, 463, 587, "Pakistan"), (6, 405, 556, "Ukraine"),
    (7, 150, 584, "Texas"), (8, 610, 630, "Papua"), (9, 288, 573, "Azores"),
    (10, 645, 685, "Australia"), (11, 545, 578, "China"),
    (12, 595, 588, "Japan"), (13, 496, 579, "Ladakh"), (14, 440, 600, "Abu Dhabi"),
]

ALSO_ON = [
    (15, "Schumer to retire in 2028, ends 50 yrs", "REPORTED"),
    (16, "Doha Forum: Araghchi defends Iran", "REPORTED"),
    (17, "US F-16 down near Hormuz, pilot saved", "CONFIRMED"),
    (18, "Houthis threaten Riyadh tower, Aramco", "CLAIM"),
    (19, "France halves tourist visas for Russians", "OFFICIAL"),
    (20, "Senegal leader visits Bargny families", "REPORTED"),
    (21, "Three migrants die in Channel in 2 days", "CONFIRMED"),
    (22, "Ecuador floods kill 1, leave 3 missing", "REPORTED"),
    (23, "Surfer killed by shark off NSW coast", "CONFIRMED"),
    (24, "Meta removes 1.5m under-16 accounts", "OFFICIAL"),
    (25, "Ireland beat Poland 2-0, reach World Cup", "CONFIRMED"),
    (26, "Dunne clinches F2 title in Abu Dhabi", "CONFIRMED"),
    (27, "Truck fire in China tunnel kills 26", "CONFIRMED"),
    (28, "Blast at Russian nuclear site kills 5", "REPORTED"),
    (29, "Trump names Mike Waltz press secretary", "OFFICIAL"),
    (30, "Rain floods Gaza tents and wards", "REPORTED"),
    (31, "UK snooker final: Trump v Wu in York", "SCHEDULED"),
    (32, "Hezbollah launches campaign in Lebanon", "REPORTED"),
    (33, "EU, UK, NATO press Putin on talks date", "REPORTED"),
    (34, "Machado convoy attacked in Venezuela", "REPORTED"),
]

CHIP_COLORS = {
    "CONFIRMED": TEAL, "REPORTED": NAVY, "CLAIM": (150, 90, 10),
    "OFFICIAL": (90, 40, 90), "SCHEDULED": GREY,
}


# ---------------------------------------------------------------- hero scenes

def scene_hormuz(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, SKY)
    cv.circle(x + w - 34, y + 26, 18, (240, 200, 90))
    cv.fill_rect(x, y + h - 40, w, 40, SEA)
    for i in range(3):
        cv.line(x, y + h - 34 + i * 8, x + w, y + h - 34 + i * 8, WHITE)
    # five tankers, each hull + bridge + funnel + flame + smoke
    for i, tx in enumerate([8, 52, 96, 140, 184]):
        ty = y + h - 34
        cv.fill_rect(x + tx, ty - 16, 36, 16, (40, 40, 44))
        cv.fill_rect(x + tx + 24, ty - 28, 10, 12, (40, 40, 44))
        cv.fill_rect(x + tx + 4, ty - 22, 6, 6, (200, 60, 40))
        cv.triangle(x + tx + 8, ty - 30, x + tx + 16, ty - 52,
                    x + tx + 24, ty - 30, (235, 120, 20))
        cv.triangle(x + tx + 12, ty - 28, x + tx + 16, ty - 44,
                    x + tx + 20, ty - 28, (240, 200, 60))
        cv.circle(x + tx + 16, ty - 50, 7, (120, 120, 120))
        cv.circle(x + tx + 24, ty - 56, 5, (150, 150, 150))
    cv.fill_rect(x, y + h - 4, w, 4, (20, 60, 90))


def scene_gaza(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (232, 214, 180))
    cv.circle(x + 30, y + 26, 16, (240, 200, 90))
    base = y + h - 12
    blocks = [(8, 34, 46), (60, 22, 40), (106, 40, 52),
              (164, 28, 38), (208, 46, 28)]
    for bx, by, bw in blocks:
        cv.fill_rect(x + bx, y + by, bw, base - (y + by), (120, 108, 92))
        for wy in range(by + 10, h - 22, 18):
            for wx in range(bx + 6, bx + bw - 8, 14):
                cv.fill_rect(x + wx, y + wy, 7, 9, (60, 52, 44))
    # smoke plume + rubble + rain streaks
    cv.circle(x + 130, y + 18, 12, (110, 110, 110))
    cv.circle(x + 148, y + 8, 9, (140, 140, 140))
    cv.circle(x + 112, y + 6, 8, (140, 140, 140))
    for i, rx in enumerate([14, 60, 120, 180, 214]):
        cv.triangle(x + rx, base + 12, x + rx + 12, base - 6,
                    x + rx + 24, base + 12, (90, 80, 68))
    for i in range(8):
        rx = x + 12 + i * 28
        cv.line(rx, y + 8, rx - 6, y + 26, (150, 170, 200))


def scene_gambia(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (238, 228, 200))
    cv.fill_rect(x, y + h - 14, w, 14, (90, 70, 40))
    # three voting drums, coloured, with candidate pictures + marbles
    drums = [(16, (176, 30, 30)), (92, (31, 58, 95)), (168, (15, 107, 92))]
    for dx, col in drums:
        cv.fill_rect(x + dx, y + 34, 56, 56, col)
        cv.circle(x + dx + 28, y + 34, 28, col)
        cv.fill_rect(x + dx + 8, y + 48, 40, 26, WHITE)
        cv.circle(x + dx + 28, y + 61, 9, (240, 200, 90))
        cv.fill_rect(x + dx, y + 90, 56, 6, (40, 40, 40))
    # marbles dropping into the first drum + a bell
    for i, my in enumerate([8, 16, 24]):
        cv.circle(x + 44, y + my, 5, (220, 220, 230))
    cv.circle(x + 200, y + 16, 10, GOLD)
    cv.fill_rect(x + 196, y + 26, 8, 6, GOLD)


def scene_israel(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, SKY)
    cv.circle(x + w - 32, y + 24, 15, (240, 200, 90))
    # parliament: dome + columns + steps
    base = y + h - 6
    cv.fill_rect(x + 20, base - 22, 196, 8, (200, 190, 170))
    cv.fill_rect(x + 30, base - 14, 176, 8, (200, 190, 170))
    cv.fill_rect(x + 40, base - 6, 156, 6, (200, 190, 170))
    for i in range(6):
        cv.fill_rect(x + 44 + i * 30, y + 46, 12, base - 22 - (y + 46),
                     (235, 230, 215))
    cv.fill_rect(x + 40, y + 38, 156, 8, (235, 230, 215))
    cv.circle(x + 118, y + 38, 24, (235, 230, 215))
    cv.fill_rect(x + 94, y + 38, 48, 6, (235, 230, 215))
    # clock showing midnight + podium
    cv.circle(x + 118, y + 18, 14, WHITE)
    cv.ring(x + 118, y + 18, 14, INK, 1)
    cv.line(x + 118, y + 18, x + 118, y + 8, INK)
    cv.fill_rect(x + 200, base - 26, 26, 20, (120, 60, 40))
    cv.fill_rect(x + 204, base - 34, 18, 8, (120, 60, 40))


SCENES = [scene_hormuz, scene_gaza, scene_gambia, scene_israel]

# ---------------------------------------------------------------- layout

def draw_chip(cv, x, y, label):
    col = CHIP_COLORS.get(label, GREY)
    w = text_width(label, "BOLD", 1) + 12
    cv.fill_rect(x, y, w, 20, col)
    draw_text(cv, x + 6, y + 2, label, WHITE, "BOLD", 1)
    return w


def draw_header(cv):
    cv.fill_rect(0, 0, W, 8, RED)
    draw_text(cv, 12, 20, "THE WORLD IN ONE DAY", RED, "BOLD", 1)
    draw_text(cv, W - 12 - text_width("SUNDAY EDITION  •  No. 341", "REG", 1),
              20, "SUNDAY EDITION  •  No. 341", GREY, "REG", 1)
    draw_text_centred(cv, W // 2, 40, "SUNDAY 6 DECEMBER 2026", INK, "BOLD", 3)
    draw_text_centred(
        cv, W // 2, 92,
        "34 stories from one day — every event happened or was first reported on 6 December 2026",
        INK, "REG", 1)
    cv.hline(12, 112, W - 24, INK, 2)


def draw_numbers(cv):
    y = 120
    cv.fill_rect(0, y, W, 78, NAVY)
    cell = W // 6
    for i, (num, label) in enumerate(NUMBERS):
        x = i * cell + 12
        draw_text(cv, x, y + 8, num, GOLD, "BOLD", 2)
        draw_wrapped(cv, x, y + 44, label, WHITE, "REG", 1, cell - 20, 17)
        if i:
            cv.vline(i * cell, y + 10, 58, (90, 110, 150), 1)


def draw_hero(cv):
    y = 206
    card_w = 244
    gap = 8
    x0 = 12
    for i, story in enumerate(HERO):
        x = x0 + i * (card_w + gap)
        cv.fill_rect(x, y, card_w, 244, PAPER)
        cv.rect(x, y, card_w, 244, LIGHT_LINE, 1)
        SCENES[i](cv, x + 1, y + 1, card_w - 2, 112)
        draw_text(cv, x + 8, y + 120, story["kicker"], RED, "BOLD", 1)
        n = draw_wrapped(cv, x + 8, y + 138, story["head"], INK, "BOLD", 1,
                         card_w - 16, 18)
        dy = y + 138 + n * 18 + 2
        draw_wrapped(cv, x + 8, dy, story["detail"], INK, "REG", 1,
                     card_w - 16, 16)
        draw_chip(cv, x + 8, y + 216, story["chip"])
        src = story["source"]
        draw_text(cv, x + card_w - 8 - text_width(src, "REG", 1), y + 218,
                  src, GREY, "REG", 1)
        num = str(story["num"])
        cv.circle(x + card_w - 16, y + 16, 13, RED)
        draw_text_centred(cv, x + card_w - 16, y + 8, num, WHITE, "BOLD", 1)


def draw_timeline(cv):
    y = 458
    cv.fill_rect(0, y, W, 66, (232, 224, 200))
    draw_text(cv, 12, y + 8, "SUNDAY IN UTC", RED, "BOLD", 1)
    cell = W // 6
    for i, (t, txt) in enumerate(TIMELINE):
        x = i * cell + 12
        draw_text(cv, x, y + 26, t + " UTC", INK, "BOLD", 1)
        draw_wrapped(cv, x, y + 44, txt, INK, "REG", 1, cell - 20, 15)
        if i:
            cv.vline(i * cell, y + 26, 34, LIGHT_LINE, 1)


def draw_map(cv):
    x0, y0, mw, mh = 12, 532, 700, 184
    cv.fill_rect(x0, y0, mw, mh, (214, 232, 240))
    cv.rect(x0, y0, mw, mh, LIGHT_LINE, 1)
    draw_text(cv, x0 + 8, y0 + 6, "WORLD MAP — PINS 1–14", NAVY, "BOLD", 1)
    # stylised continents (rough shapes, positions only approximate)
    land = (206, 196, 160)
    cv.polygon([(x0 + 20, y0 + 30), (x0 + 90, y0 + 18), (x0 + 150, y0 + 26),
                (x0 + 168, y0 + 44), (x0 + 150, y0 + 62), (x0 + 118, y0 + 76),
                (x0 + 88, y0 + 82), (x0 + 58, y0 + 66), (x0 + 28, y0 + 50),
                (x0 + 14, y0 + 38)], land)
    cv.polygon([(x0 + 150, y0 + 100), (x0 + 185, y0 + 94), (x0 + 205, y0 + 110),
                (x0 + 196, y0 + 142), (x0 + 176, y0 + 168), (x0 + 160, y0 + 142),
                (x0 + 144, y0 + 118)], land)
    cv.polygon([(x0 + 330, y0 + 32), (x0 + 372, y0 + 20), (x0 + 396, y0 + 32),
                (x0 + 386, y0 + 52), (x0 + 350, y0 + 56), (x0 + 330, y0 + 46)], land)
    cv.polygon([(x0 + 330, y0 + 74), (x0 + 372, y0 + 68), (x0 + 402, y0 + 84),
                (x0 + 396, y0 + 118), (x0 + 372, y0 + 152), (x0 + 346, y0 + 142),
                (x0 + 330, y0 + 108)], land)
    cv.polygon([(x0 + 400, y0 + 26), (x0 + 650, y0 + 16), (x0 + 682, y0 + 46),
                (x0 + 642, y0 + 76), (x0 + 580, y0 + 90), (x0 + 520, y0 + 86),
                (x0 + 460, y0 + 66), (x0 + 420, y0 + 50), (x0 + 400, y0 + 40)], land)
    cv.polygon([(x0 + 600, y0 + 152), (x0 + 660, y0 + 146), (x0 + 676, y0 + 166),
                (x0 + 640, y0 + 182), (x0 + 604, y0 + 172)], land)
    # equator
    for xx in range(x0 + 4, x0 + mw - 4, 12):
        cv.fill_rect(xx, y0 + 108, 7, 1, (140, 160, 175))
    for num, px, py, _name in PINS:
        cv.circle(px, py, 12, WHITE)
        cv.circle(px, py, 11, RED)
        draw_text_centred(cv, px, py - 8, str(num), WHITE, "BOLD", 1)
    # Middle East inset
    ix, iy, iw, ih = 724, 532, 288, 184
    cv.fill_rect(ix, iy, iw, ih, PAPER)
    cv.rect(ix, iy, iw, ih, LIGHT_LINE, 1)
    draw_text(cv, ix + 8, iy + 6, "MIDDLE EAST — ZOOM", RED, "BOLD", 1)
    cv.polygon([(ix + 20, iy + 40), (ix + 130, iy + 30), (ix + 260, iy + 44),
                (ix + 268, iy + 120), (ix + 180, iy + 160), (ix + 60, iy + 150),
                (ix + 16, iy + 100)], (222, 210, 178))
    # the Gulf, drawn as a blue wedge
    cv.polygon([(ix + 150, iy + 70), (ix + 210, iy + 60), (ix + 240, iy + 90),
                (ix + 200, iy + 110), (ix + 160, iy + 96)], SEA)
    inset_pins = [(1, 200, 82, "Hormuz"), (2, 108, 108, "Gaza"),
                  (4, 132, 78, "Israel"), (16, 168, 124, "Doha"),
                  (18, 148, 140, "Riyadh"), (5, 246, 66, "Pakistan")]
    for num, px, py, name in inset_pins:
        px += ix
        py += iy
        cv.circle(px, py, 11, WHITE)
        cv.circle(px, py, 10, RED)
        draw_text_centred(cv, px, py - 8, str(num), WHITE, "BOLD", 1)
        draw_text_centred(cv, px, py + 13, name, INK, "REG", 1)
    draw_text(cv, ix + 8, iy + ih - 20, "1 Hormuz  •  2 Gaza  •  4 Israel",
              GREY, "REG", 1)


def draw_also_on(cv):
    y = 724
    draw_text(cv, 12, y, "ALSO ON — 15 TO 34", RED, "BOLD", 1)
    cv.hline(12, y + 20, W - 24, INK, 2)
    col_w = 496
    for idx, (num, head, chip) in enumerate(ALSO_ON):
        col = idx // 10
        row = idx % 10
        x = 12 + col * (col_w + 8)
        ry = y + 26 + row * 20
        draw_text(cv, x, ry, str(num) + ".", RED, "BOLD", 1)
        hx = x + 34
        max_head = col_w - 34 - 118
        lines = wrap_text(head, "REG", 1, max_head)
        draw_text(cv, hx, ry, lines[0], INK, "REG", 1)
        chip_x = x + col_w - 112
        draw_chip(cv, chip_x, ry - 2, chip)


def draw_footer(cv):
    y = 952
    cv.fill_rect(0, y, W, 44, RED)
    draw_text(cv, 12, y + 6,
              "DATE CHECK — NOT 6 DECEMBER, SO NOT IN THIS PAPER:",
              WHITE, "BOLD", 1)
    draw_text(cv, 12, y + 24,
              "Gambia polls 5 Dec  •  Hadjar pole in qualifying 5 Dec  •  "
              "China test late Oct, revealed 5 Dec  •  Ladakh polls 4 Dec",
              WHITE, "REG", 1)
    draw_text_centred(
        cv, W // 2, 1002,
        "Sources: Reuters, AP, NYT, Al Jazeera, AFP, UKMTO, IEC Gambia, Formula 1, TNT Sports — all events 6 December 2026",
        GREY, "REG", 1)


def build():
    cv = Canvas(W, H, CREAM)
    draw_header(cv)
    draw_numbers(cv)
    draw_hero(cv)
    draw_timeline(cv)
    draw_map(cv)
    draw_also_on(cv)
    draw_footer(cv)
    return cv


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    size = write_png(build(), path)
    print("wrote %s (%d bytes)" % (path, size))


if __name__ == "__main__":
    main()
