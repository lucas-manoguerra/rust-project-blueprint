use proptest::prelude::*;
use rust_project_blueprint::sum_checked;

proptest! {
    #[test]
    fn checked_sum_matches_i64(a in any::<i32>(), b in any::<i32>()) {
        let expected = i64::from(a) + i64::from(b);
        prop_assert_eq!(sum_checked(a, b), i32::try_from(expected).ok());
    }
}
