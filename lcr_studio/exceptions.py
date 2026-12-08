class LCRStudioError(Exception): pass
class DeviceConnectionError(LCRStudioError): pass
class ProtocolError(LCRStudioError): pass
class CalibrationError(LCRStudioError): pass
