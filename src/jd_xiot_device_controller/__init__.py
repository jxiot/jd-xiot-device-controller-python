"""JD xIoT 设备类注册模块.

用于统一注册各类京东智能设备类到 device_mapping 中
"""

import importlib

# 注册设备类到device_mapping中
from .jd._light._jdznsd04sy.device_jdznsd04sy import DeviceJdznsd04sy
from .jd._light._jdznxtd02sy.device_jdznxtd02sy import DeviceJdznxtd02sy
from .jd._light._jdznxtd01sy.device_jdznxtd01sy import DeviceJdznxtd01sy
from .jd._light._jdznxtd03sy.device_jdznxtd03sy import DeviceJdznxtd03sy
from .jd._light._jdznsd01sy.device_jdznsd01sy import DeviceJdznsd01sy
from .jd._light._jdzntd02sy.device_jdzntd02sy import DeviceJdzntd02sy
from .jd._light._jdzntd01sy.device_jdzntd01sy import DeviceJdzntd01sy
from .jd._switch._jdzn3kg03lf.device_jdzn3kg03lf import DeviceJdzn3kg03lf
from .jd._switch._jdzn2kg02lf.device_jdzn2kg02lf import DeviceJdzn2kg02lf
from .jd._switch._jdzn1kg01lf.device_jdzn1kg01lf import DeviceJdzn1kg01lf
from .jd._curtain._jdzncl01dy.device_jdzncl01dy import DeviceJdzncl01dy
from .jd._switch._jdzn1kg04lf.device_jdzn1kg04lf import DeviceJdzn1kg04lf
from .jd._switch._jdzn2kg05lf.device_jdzn2kg05lf import DeviceJdzn2kg05lf
from .jd._switch._jdzn3kg06lf.device_jdzn3kg06lf import DeviceJdzn3kg06lf
from .jd._gateway._jdzhp02qs.device_jdzhp02qs_v2 import DeviceJdzhp02qsV2
from .jd._gateway._jdzhp02qs.device_jdzhp02qs import DeviceJdzhp02qs
from .jd._gateway._jdzhp01qs.device_jdzhp01qs_v2 import DeviceJdzhp01qsV2
from .jd._gateway._jdzhp01qs.device_jdzhp01qs import DeviceJdzhp01qs
from .jd._light._jdznsd02sy.device_jdznsd02sy import DeviceJdznsd02sy
from .jd._light._jdznsd03sy.device_jdznsd03sy import DeviceJdznsd03sy
from .jd._light._qilledai.device_qil_led_ai import DeviceQilLedAi
from .jd._light._d1max150.device_d1_max_150 import DeviceD1Max150
from .jd._waterpurifier._jdznjsq01ol.device_jdznjsq01ol import DeviceJdznjsq01ol
from .jd._light._jdfl31.device_jd_fl31 import DeviceJdFl31
from .canpro._shower._sh3xc02n.device_sh3xc_02n import DeviceSh3xc02n
from .jd._airconditioner._e5f1b76.device_e5f1b76 import DeviceE5f1b76
from .arrow._toilet._ad828a.device_ad828a import DeviceAd828a
from .fszckj008._bathheater._zc233603302.device_zc2336033_02 import DeviceZc233603302
from .chiarune._teabar._mydan7009b.device_my_dan7009b import DeviceMyDan7009b
from .chiarune._teabar._mydan7009.device_my_dan7009 import DeviceMyDan7009
from .vatti._hood._cxw200j6058.device_cxw_200_j6058 import DeviceCxw200J6058
from .hegii._toilet._jce723ajd.device_jce723a_jd import DeviceJce723aJd
from .skyworth._washingmachine._xqgf170dhi.device_xqgf170dhi import DeviceXqgf170dhi
from .mbo._airconditioner._mbo001.device_mbo001 import DeviceMbo001
from .uascent._fan._fsdc35d1r.device_fs_dc35d1r import DeviceFsDc35d1r
from .mbo._airconditioner._kfr50gw.device_kfr_50gw import DeviceKfr50gw
from .luffabenz._smartbed._luffabenzxpro.device_luffabenz_xpro import DeviceLuffabenzXpro
from .uascent._fan._20176.device_20176 import Device20176
from .tecforcare._smartbed._tkcareprov1.device_tk_care_pro_v1 import DeviceTkCareProV1
from .depelec._steamoven._td55i.device_td55i import DeviceTd55i
from .irest._massagechair._a3250.device_a3250 import DeviceA3250
from .meitai._airpurifier._kj900fx99.device_kj900f_x99 import DeviceKj900fX99
DeviceHzwb9100P01gd = importlib.import_module(".41192832._shower._hzwb9100p01gd.device_hzwb9100_p01gd", __name__).DeviceHzwb9100P01gd
from .hicon._icemaker._hzbq0255jd.device_hzbq_0255_jd import DeviceHzbq0255Jd
from .frestec._airconditioner._kfr35gwj22bpd221.device_kfr_35gw_j22bpd22_1 import DeviceKfr35gwJ22bpd221
from .frestec._airconditioner._kfr51lwj11bpd111.device_kfr_51lw_j11bpd11_1 import DeviceKfr51lwJ11bpd111
from .frestec._airconditioner._kfr72lwj11bpd111.device_kfr_72lw_j11bpd11_1 import DeviceKfr72lwJ11bpd111
from .midea._radiator._hyr22xgr.device_hyr22xgr import DeviceHyr22xgr
from .tcl._washingmachine._jzxy1s.device_jzxy1s import DeviceJzxy1s
from .jingheng._bathroomcabinet._6888.device_6888 import Device6888
from .tcl._airconditioner._f1pro.device_f1_pro import DeviceF1Pro
DeviceHdz309lbMax = importlib.import_module(".41192832._toilet._hdz309lbmax.device_hdz309lb_max", __name__).DeviceHdz309lbMax
from .fsl._light._jzfy.device_jz_fy import DeviceJzFy
from .deerma._storagewaterheater._awh1286.device_awh1286 import DeviceAwh1286
from .deerma._storagewaterheater._awh1289.device_awh1289 import DeviceAwh1289
from .zssjwsm._scale._in4905whr.device_in4905whr import DeviceIn4905whr
from .pmfbj._light._hhlt0706.device_hhlt0706 import DeviceHhlt0706
from .xihuan._outlet._l2.device_l2 import DeviceL2
from .kaxfree._coffeemachine._sa03d.device_sa03d import DeviceSa03d
from .changdi._cooker._cd7002.device_cd7002 import DeviceCd7002
from .shinva._airsterilizer._spaceyd60n1.device_space_y_d60_n1 import DeviceSpaceYD60N1
from .haers._smartcup._hdm45016debug.device_hdm_450_16_debug import DeviceHdm45016Debug
from .zc688._bathheater._jzm1.device_jz_m1 import DeviceJzM1
from .tcl._washingmachine._jzxy1.device_jzxy1 import DeviceJzxy1
from .vanward._storagewaterheater._a6prox.device_a6prox import DeviceA6prox
from .changdi._oven._tc42w2j.device_tc42w2j import DeviceTc42w2j
from .zc688._bathheater._jzai1.device_jz_ai1 import DeviceJzAi1
from .yijian._treadmill._jd001ultraai.device_jd001ultra_ai import DeviceJd001ultraAi
from .jdsjxx._smarttowelrack._jzm10d.device_jz_m10d import DeviceJzM10d
from .jdsjxx._light._jdo20.device_jdo_20 import DeviceJdo20
from .fsl._light._jzfyqk.device_jz_fy_qk import DeviceJzFyQk
from .hisense._storagewaterheater._es60e7ai.device_es60_e7ai import DeviceEs60E7ai
from .l001038640._bathheater._ro.device_ro import DeviceRo
from .fsl._light._jzfyjx.device_jz_fy_jx import DeviceJzFyJx
from .depelec._steamoven._td55ultrai.device_td55ultrai import DeviceTd55ultrai
from .jdsjxx._smarttowelrack._jzm18pro.device_jz_m18pro import DeviceJzM18pro

__all__ = [
    "DeviceJdznsd04sy",
    "DeviceJdznxtd02sy",
    "DeviceJdznxtd01sy",
    "DeviceJdznxtd03sy",
    "DeviceJdznsd01sy",
    "DeviceJdzntd02sy",
    "DeviceJdzntd01sy",
    "DeviceJdzn3kg03lf",
    "DeviceJdzn2kg02lf",
    "DeviceJdzn1kg01lf",
    "DeviceJdzncl01dy",
    "DeviceJdzn1kg04lf",
    "DeviceJdzn2kg05lf",
    "DeviceJdzn3kg06lf",
    "DeviceJdzhp02qsV2",
    "DeviceJdzhp02qs",
    "DeviceJdzhp01qsV2",
    "DeviceJdzhp01qs",
    "DeviceJdznsd02sy",
    "DeviceJdznsd03sy",
    "DeviceQilLedAi",
    "DeviceD1Max150",
    "DeviceJdznjsq01ol",
    "DeviceJdFl31",
    "DeviceSh3xc02n",
    "DeviceE5f1b76",
    "DeviceAd828a",
    "DeviceZc233603302",
    "DeviceMyDan7009b",
    "DeviceMyDan7009",
    "DeviceCxw200J6058",
    "DeviceJce723aJd",
    "DeviceXqgf170dhi",
    "DeviceMbo001",
    "DeviceFsDc35d1r",
    "DeviceKfr50gw",
    "DeviceLuffabenzXpro",
    "Device20176",
    "DeviceTkCareProV1",
    "DeviceTd55i",
    "DeviceA3250",
    "DeviceKj900fX99",
    "DeviceHzwb9100P01gd",
    "DeviceHzbq0255Jd",
    "DeviceKfr35gwJ22bpd221",
    "DeviceKfr51lwJ11bpd111",
    "DeviceKfr72lwJ11bpd111",
    "DeviceHyr22xgr",
    "DeviceJzxy1s",
    "Device6888",
    "DeviceF1Pro",
    "DeviceHdz309lbMax",
    "DeviceJzFy",
    "DeviceAwh1286",
    "DeviceAwh1289",
    "DeviceIn4905whr",
    "DeviceHhlt0706",
    "DeviceL2",
    "DeviceSa03d",
    "DeviceCd7002",
    "DeviceSpaceYD60N1",
    "DeviceHdm45016Debug",
    "DeviceJzM1",
    "DeviceJzxy1",
    "DeviceA6prox",
    "DeviceTc42w2j",
    "DeviceJzAi1",
    "DeviceJd001ultraAi",
    "DeviceJzM10d",
    "DeviceJdo20",
    "DeviceJzFyQk",
    "DeviceEs60E7ai",
    "DeviceRo",
    "DeviceJzFyJx",
    "DeviceTd55ultrai",
    "DeviceJzM18pro",
]
