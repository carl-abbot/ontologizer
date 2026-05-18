# Interface semantic review: User Type versus Role

## Surface

Admin user management screen.

## Semantic map

| UI element or label | Mapped concept | Issue | Recommendation |
|---|---|---|---|
| User type | Role or account classification | Ambiguous. Could mean permission role, billing seat type, or user category. | Replace with a more precise label. |
| Role | Role | Clear if it controls permissions. | Use consistently for permission-bearing actor category. |

## User impact

Users may think “User type” and “Role” are different permission systems. This increases cognitive load and may cause incorrect access configuration.

## Suggested change

Use “Role” for permission-bearing categories. If another distinction is needed, name it specifically, such as “Seat type,” “Account status,” or “Member type.”
