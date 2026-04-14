import java.util.Scanner;
public class rectangle {
    public static void main(String[] args){
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter the length: ");
        float l = sc.nextFloat();

        System.out.print("Enter the breath: ");
        float b = sc.nextFloat();


        System.out.println("Area: "+ l*b);
        sc.close();;
    }
}

