import re
class ContradictionDetector:
    @staticmethod
    def find_numeric_conflicts(chunks):
        nums = {}
        conflicts = []
        for idx, c in enumerate(chunks):
            for m in re.finditer(r"(\w+)\s+(?:is|=)\s+(\d+)", c.lower()):
                k, v = m.group(1), m.group(2)
                if k in nums and nums[k] != v: conflicts.append((k, nums[k], v))
                nums[k] = v
        return conflicts
