from lcr_studio.calibration.cal_manager import CalibrationManager
def test_cal():
    cm = CalibrationManager(); cm.use_lead_comp = False
    assert cm.apply(100+0j, 1000.0) == 100+0j
