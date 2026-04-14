import java.util.Scanner;
public class Number{
     public static void main(String [] args){
        Scanner sc = new Scanner(System.in);


        System.out.println("Enter first number: ");
        float num1 = sc.nextFloat();

        System.out.println("Enter second number: ");
        float num2 = sc.nextFloat();

        System.out.println("Choose operation(+,-,/,%): ");
        char operation = sc.next().charAt(0);
       float result = 0;
         switch(operation) {
    case '+':
        result = num1 + num2;
        break;
    case '-':
        result = num1 - num2;
        break;
    case '*':
        result = num1 * num2;
        break;
    case '/':
        if(num2 != 0) result = num1 / num2;
        else {
            System.out.println("Cannot divide by zero");
            return;
        }
        break;
    case '%':
        if(num2 != 0) result = num1 % num2;
        else {
            System.out.println("Cannot divide by zero");
            return;
        }
        break;
      default:
        System.out.println("Invalid operation");
        return;
}

         System.out.println("Result: " + result);
        

    }
    
}