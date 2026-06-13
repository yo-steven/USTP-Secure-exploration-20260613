import unittest
import struct
from packet import USTPPacket, mkp, MAGIC, HEADER_FMT, HEADER_SIZE, MAX_PAYLOAD, TYPE_DATA


class TestPacket(unittest.TestCase):
    def test_mkp_defaults(self):
        pkt = mkp(TYPE_DATA, seq=1, stream_pos=100, payload=b'hello')
        self.assertEqual(pkt.pkt_type, TYPE_DATA)
        self.assertEqual(pkt.seq, 1)
        self.assertEqual(pkt.stream_pos, 100)
        self.assertEqual(pkt.payload, b'hello')
        self.assertEqual(pkt.flags, 0)

    def test_to_bytes_roundtrip(self):
        pkt = mkp(TYPE_DATA, seq=42, stream_pos=999, payload=b'test payload')
        raw = pkt.to_bytes()
        parsed = USTPPacket.from_bytes(raw)
        self.assertEqual(pkt, parsed)

    def test_max_payload(self):
        payload = b'x' * MAX_PAYLOAD
        pkt = mkp(TYPE_DATA, payload=payload)
        raw = pkt.to_bytes()
        self.assertEqual(len(raw), HEADER_SIZE + MAX_PAYLOAD)

    def test_payload_too_large(self):
        payload = b'x' * (MAX_PAYLOAD + 1)
        with self.assertRaises(ValueError):
            mkp(TYPE_DATA, payload=payload).to_bytes()

    def test_from_bytes_too_short(self):
        with self.assertRaises(ValueError):
            USTPPacket.from_bytes(b'short')

    def test_from_bytes_bad_magic(self):
        raw = b'BAD1' + struct.pack('BBIQH', 1, 0, 0, 0, 0) + b'x'
        with self.assertRaises(ValueError):
            USTPPacket.from_bytes(raw)

    def test_from_bytes_payload_mismatch(self):
        header = struct.pack(HEADER_FMT, MAGIC, 1, 0, 0, 0, 5)  # length=5
        raw = header + b'short'
        with self.assertRaises(ValueError):
            USTPPacket.from_bytes(raw)

    def test_flags_preserved(self):
        pkt = mkp(TYPE_DATA, seq=10, stream_pos=0, payload=b'data', flags=0b1010)
        raw = pkt.to_bytes()
        parsed = USTPPacket.from_bytes(raw)
        self.assertEqual(parsed.flags, 0b1010)

    def test_empty_payload(self):
        pkt = mkp(TYPE_DATA, seq=0, stream_pos=0, payload=b'')
        raw = pkt.to_bytes()
        self.assertEqual(len(raw), HEADER_SIZE)
        parsed = USTPPacket.from_bytes(raw)
        self.assertEqual(parsed.payload, b'')


if __name__ == '__main__':
    unittest.main()
