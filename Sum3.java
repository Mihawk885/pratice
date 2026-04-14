import java.util.Scanner;
public class Sum3 {
    public static void main(String[] args) {
         int a;
         int b;
         int c;
         Scanner sc = new Scanner(System.in);

         System.out.println("Enter 1st number: ");
         a = sc.nextInt();
         System.out.println("Enter 2st number: ");
         b = sc.nextInt();
         System.out.println("Enter 3st number: ");
         c = sc.nextInt();

         int sum = a+b+c;
         System.out.println("Sum: "+ sum);
         
         sc.close();
    }
}
