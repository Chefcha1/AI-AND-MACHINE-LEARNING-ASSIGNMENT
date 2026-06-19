# ============================================================
#  Python Exercises — Charity Okechukwu
# ============================================================


# ────────────────────────────────────────────────────────────
# Exercise 1 — Your Name, Your Cipher
# ────────────────────────────────────────────────────────────

def encrypt(name, shift):
    result = ""
    for ch in name:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result += chr((ord(ch) - base + shift) % 26 + base)
        else:
            result += ch
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)

full_name   = "Charity Okechukwu"
first_name  = "Charity"
shift_value = len(first_name)   # 7

encrypted = encrypt(full_name, shift_value)
decrypted = decrypt(encrypted, shift_value)

print("=" * 50)
print("EXERCISE 1 — NAME CIPHER")
print("=" * 50)
print(f"Original  : {full_name}")
print(f"Shift     : {shift_value} (length of '{first_name}')")
print(f"Encrypted : {encrypted}")
print(f"Decrypted : {decrypted}")
print()



# ────────────────────────────────────────────────────────────
# Exercise 4 — Phone Contact Deduplicator
# ────────────────────────────────────────────────────────────

raw_contacts = [
    "Adaeze Obi", "Funmilayo Bello", "Tunde Adeyemi", "  tunde adeyemi ",
    "Ngozi Chukwu", "Emeka Eze", "Sola Akinwale", "Bisi Okafor",
    "Chidi Nwosu", "Amaka Igwe", "  Amaka Igwe", "Yemi Fashola",
    "Kemi Oduola", "YEMI FASHOLA", "Damilola Adekunle", "Nneka Obi",
    "Damilola Adekunle ", "Musa Aliyu", "Fatima Bello", "NGOZI CHUKWU"
]

def clean(name):
    return " ".join(name.strip().split()).title()

cleaned      = [clean(c) for c in raw_contacts]
seen         = set()
duplicates   = []
unique_list  = []

for name in cleaned:
    if name in seen:
        duplicates.append(name)
    else:
        seen.add(name)
        unique_list.append(name)

print("=" * 50)
print("EXERCISE 4 — CONTACT DEDUPLICATOR")
print("=" * 50)
print(f"Raw contacts     : {len(raw_contacts)}")
print(f"Unique contacts  : {len(unique_list)}")
print(f"Duplicates found : {len(duplicates)}")
print("\nDuplicates detected:")
for d in sorted(set(duplicates)):
    print(f"  • {d}")
print("\nCleaned contact list:")
for i, name in enumerate(sorted(unique_list), 1):
    print(f"  {i:>2}. {name}")
print()



# ────────────────────────────────────────────────────────────
# Exercise 6 — Class Attendance Tracker
# ────────────────────────────────────────────────────────────

all_students = {
    "Charity", "Adaeze", "Emeka", "Tunde", "Ngozi",
    "Chidi", "Yemi", "Kemi", "Bisi", "Sola", "Amaka", "Funmi"
}

monday    = {"Charity", "Adaeze", "Emeka", "Tunde", "Ngozi", "Chidi", "Yemi"}
tuesday   = {"Charity", "Emeka", "Ngozi", "Kemi", "Bisi", "Sola", "Yemi"}
wednesday = {"Charity", "Tunde", "Ngozi", "Emeka", "Amaka", "Funmi", "Yemi"}

attended_all   = monday & tuesday & wednesday
missed_one     = (monday | tuesday | wednesday) - attended_all
came_once      = set()
for s in all_students:
    days = sum([s in monday, s in tuesday, s in wednesday])
    if days == 1:
        came_once.add(s)
never_attended = all_students - (monday | tuesday | wednesday)

print("=" * 50)
print("EXERCISE 6 — ATTENDANCE TRACKER")
print("=" * 50)
print(f"Attended all 3 days : {', '.join(sorted(attended_all))}")
print(f"Missed at least 1   : {', '.join(sorted(missed_one))}")
print(f"Came exactly once   : {', '.join(sorted(came_once)) or 'None'}")
print(f"Never attended      : {', '.join(sorted(never_attended)) or 'None'}")
print()



# ────────────────────────────────────────────────────────────
# Exercise 8 — The Vowel DNA Test
# ────────────────────────────────────────────────────────────

my_name       = "Charity Okechukwu"
mothers_name  = "Chidinma Okechukwu"
street_name   = "Awolowo Road"

combined = my_name + mothers_name + street_name
no_spaces = combined.replace(" ", "")
total_chars   = len(no_spaces)
unique_letters = {c.lower() for c in no_spaces if c.isalpha()}
vowels_in     = {c for c in unique_letters if c in "aeiou"}
vowel_count   = sum(1 for c in no_spaces.lower() if c in "aeiou")
vowel_pct     = (vowel_count / total_chars) * 100

freq = {}
for c in no_spaces.lower():
    if c.isalpha():
        freq[c] = freq.get(c, 0) + 1
most_repeated = max(freq, key=freq.get)

all_five_vowels = {"a", "e", "i", "o", "u"}.issubset(vowels_in)

print("=" * 50)
print("EXERCISE 8 — VOWEL DNA TEST")
print("=" * 50)
print(f"Combined string  : {combined}")
print(f"Total chars      : {total_chars} (spaces excluded)")
print(f"Unique letters   : {', '.join(sorted(unique_letters))}")
print(f"Vowel percentage : {vowel_pct:.1f}%")
print(f"Most repeated    : '{most_repeated}' ({freq[most_repeated]}x)")
print(f"All 5 vowels?    : {'Yes' if all_five_vowels else 'No'}")
print(f"Vowels present   : {', '.join(sorted(vowels_in))}")
print()


