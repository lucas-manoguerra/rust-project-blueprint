use rust_project_blueprint::sum_checked;

#[test]
fn public_contract_is_available_to_consumers() {
    assert_eq!(sum_checked(19, 23), Some(42));
}
