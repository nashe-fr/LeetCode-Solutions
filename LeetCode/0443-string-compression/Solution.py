class Solution:
    def compress(self, chars: list[str]) -> int:
        write = 0
        read = 0
        n = len(chars)

        while read < n:
            group_start = read
            while read < n and chars[read] == chars[group_start]:
                read += 1

            chars[write] = chars[group_start]
            write += 1

            count = read - group_start
            if count > 1:
                for digit in str(count):
                    chars[write] = digit
                    write += 1

        return write        