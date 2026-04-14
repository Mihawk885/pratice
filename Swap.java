public class Swap {
    public static void main (String[] args ){
        int a = 5;
        int b = 6;

        a =  a+b;
        b=a-b;
         a=a-b;

         System.out.println("Swap: a= "+a+",b= "+b);
    }

}
