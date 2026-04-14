import java.util.Scanner;
public class Print {
    public static void main(String[] args){
        Scanner sc = new Scanner(System.in);

        System.out.println("Enter your name: ");
        String s = sc.nextLine();

        System.out.println("Thanks "+s+" entering your name");
        sc.close();
    }
}
