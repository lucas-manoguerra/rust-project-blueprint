//! Biblioteca de ejemplo. Sustituye este módulo por la API real del proyecto.

/// Suma dos enteros sin permitir desbordamiento.
///
/// Devuelve None cuando el resultado no cabe en i32.
///
/// # Examples
///
/// ```
/// use rust_project_blueprint::sum_checked;
/// assert_eq!(sum_checked(2, 3), Some(5));
/// assert_eq!(sum_checked(i32::MAX, 1), None);
/// ```
#[must_use]
pub const fn sum_checked(left: i32, right: i32) -> Option<i32> {
    left.checked_add(right)
}

#[cfg(test)]
mod tests {
    use super::sum_checked;

    #[test]
    fn sums_values_in_range() {
        assert_eq!(sum_checked(20, 22), Some(42));
    }

    #[test]
    fn detects_positive_overflow() {
        assert_eq!(sum_checked(i32::MAX, 1), None);
    }

    #[test]
    fn detects_negative_overflow() {
        assert_eq!(sum_checked(i32::MIN, -1), None);
    }
}
