# Created By: Shankar Adhikary (hacker_anna)
"""Sends a minimal DICOM image to test the InstitutionName field."""

import argparse
from datetime import datetime

from pydicom.dataset import Dataset, FileMetaDataset
from pydicom.uid import ExplicitVRLittleEndian, generate_uid
from pynetdicom import AE


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", required=True, help="IP of the Lab Machine")
    parser.add_argument("--port", type=int, default=11112)
    parser.add_argument("--called-ae", required=True, help="AE Title of the PACS")
    parser.add_argument("--calling-ae", required=True, help="AE Title of the equipment")
    parser.add_argument("--institution", required=True, help="InstitutionName value")
    args = parser.parse_args()

    if len(args.institution.encode("utf-8")) > 64:
        parser.error("InstitutionName exceeds the 64-byte limit of VR LO")

    ds = Dataset()
    ds.file_meta = FileMetaDataset()
    ds.file_meta.TransferSyntaxUID = ExplicitVRLittleEndian
    ds.SOPClassUID = "1.2.840.10008.5.1.4.1.1.7"  # Secondary Capture
    ds.SOPInstanceUID = generate_uid()
    ds.StudyInstanceUID = generate_uid()
    ds.SeriesInstanceUID = generate_uid()
    ds.PatientName = "Probe^Metadata"
    ds.PatientID = "SQ3-METADATA-PROBE"
    ds.StudyID = "PROBE"
    ds.Modality = "OT"
    ds.SeriesNumber = 1
    ds.InstanceNumber = 1
    ds.StudyDate = datetime.now().strftime("%Y%m%d")
    ds.StudyTime = datetime.now().strftime("%H%M%S")
    ds.ContentDate = ds.StudyDate
    ds.ContentTime = ds.StudyTime
    ds.ConversionType = "WSD"
    ds.Rows = 1
    ds.Columns = 1
    ds.SamplesPerPixel = 1
    ds.PhotometricInterpretation = "MONOCHROME2"
    ds.BitsAllocated = 8
    ds.BitsStored = 8
    ds.HighBit = 7
    ds.PixelRepresentation = 0
    ds.PixelData = b"\x00"
    ds.InstitutionName = args.institution

    ae = AE(ae_title=args.calling_ae)
    ae.add_requested_context(ds.SOPClassUID, ExplicitVRLittleEndian)
    ae.acse_timeout = 5
    ae.dimse_timeout = 8
    ae.network_timeout = 8

    assoc = ae.associate(args.target, args.port, ae_title=args.called_ae)
    if not assoc.is_established:
        raise SystemExit("DICOM association not established")
    try:
        status = assoc.send_c_store(ds)
        if status is None or "Status" not in status:
            raise SystemExit("C-STORE without response")
        print(f"C-STORE: 0x{status.Status:04x}")
    finally:
        assoc.release()


if __name__ == "__main__":
    main()
