use rust_project_blueprint::sum_checked;

fn main() {
    match sum_checked(20, 22) {
        Some(value) => println!("Resultado: {value}"),
        None => eprintln!("La suma excede el rango de i32"),
    }
}
