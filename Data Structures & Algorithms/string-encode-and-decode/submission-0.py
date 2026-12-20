class Solution:

    def encode(self, strs: List[str]) -> str:
        split = "Ishaan"
        encodedList = []
        for item in strs:
            encodedList.append(item)
            encodedList.append(split)
        encoded_string = "".join(encodedList)
        return encoded_string
    def decode(self, s: str) -> List[str]:
            decoded_strs = s.split("Ishaan")
            decoded_strs.pop(len(decoded_strs) - 1)
            return decoded_strs
