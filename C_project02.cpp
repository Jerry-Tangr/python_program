#include<iostream>
#include<string>
#include<fstream>
#include<ctime>
#include<sstream>
#include <windows.h>
using namespace std; 

string transform_unite(int num){
    string unite_str;
    switch (num)
    {
    case 0:
        unite_str = "";
        break;
    
    case 1:
        unite_str = "one";
        break;

    case 2:
        unite_str = "two";
        break;

    case 3:
        unite_str = "three";
        break;

    case 4:
        unite_str = "four";
        break;

    case 5:
        unite_str = "five";
        break;

    case 6:
        unite_str = "six";
        break;

    case 7:
        unite_str = "seven";
        break;

    case 8:
        unite_str = "eight";
        break;

    case 9:
        unite_str = "nine";
        break;
    
    }
    return unite_str;
}

string transform_ten(int num){ 
    if(num > 1){
        switch (num)
        {
        case 2:
            return "twenty";
            break;
        
        case 3:
            return "thirty";
        
        case 4:
            return "forty";

        case 5:
            return "fifty";

        case 6:
            return "sixty";

        case 7:
            return "seventy";

        case 8:
            return "eighty";

        case 9:
            return "ninety";
        }
    }
    else{
        switch (num)
        {
        case 0:
            return "";
        
        case 1:
            return "ten";

        case 2:
            return "eleven";

        case 3:
            return "twelve";

        case 4:
            return "thirteen";

        case 5:
            return "fourteen";

        case 6:
            return "fifteen";

        case 7:
            return "sixteen";

        case 8:
            return "seventeen";

        case 9:
            return "eighteen"; 
        }
    }
}

string transform_hundred(int num){
    string hun_str;
    switch (num)
    {    
        case 1:
        hun_str = "one";
        break;

    case 2:
        hun_str = "two";   
        break;
    case 3:
        hun_str = "three";
        break;
    case 4: 
        hun_str = "four";
        break;  
    case 5:
        hun_str = "five";
        break;
    case 6:
        hun_str = "six";
        break;
    case 7:
        hun_str = "seven";
        break;
    case 8:
        hun_str = "eight";
        break;
    case 9:
        hun_str = "nine";   
        break;
    }
    return hun_str + " hundred";
}

string transform_part(int num){
    string ten_str;
    string hun_str;
    string unite_str;
    string str;
    int ten = num % 100;
    // 处理个位数
    unite_str = transform_unite(num % 10);
    // 处理十位数
    ten_str = transform_ten((num / 10) % 10);
    // 处理百位数
    hun_str = transform_hundred(num / 100);
    if(19 < ten && ten < 100){
        str = hun_str + " and " + ten_str + "-" +  unite_str;
    }
    else if(ten <= 19){
        str = hun_str + " and " + ten_str;
    }
    return str;
}

string Transform(int data[3][3]){
    string str;
    string unit[4] = {"","thousand","million","billion"};
    for(int i=2;i>=0;i--){
        int num = data[i][2]*100 + data[i][1]*10 + data[i][0];
        if(num != 0){
            str += transform_part(num)+ " " +unit[i];
        }
        if(num != 0 && i != 0){
            str += " ";
        }
    }
    return str;
}

string Time_get(){
    string str;
    time_t now = time(0);
    tm *time = localtime(&now);
    ostringstream oss;
    oss << (time->tm_year + 1900)
        << (time->tm_mon + 1)
        << time->tm_mday << "-"
        << time->tm_hour << "-"
        << time->tm_min << "-"
        << time->tm_sec;
    str = oss.str();
    return str;
}

void data_input(int data[3][3], string input){
    int len = input.size();
    for(int i=0;i<3;i++){
        if(len != 0){
            for (int j = 0; j < 3; j++){
                if(len != 0){
                    data[i][j] = input[--len]-'0';
                }
                else{
                    data[i][j] = 0;
                }
            }
        }
    }
}

int main(){
    SetConsoleOutputCP(65001);

    // 变量定义
    int data[3][3]={0};
    string input = "";
    string result;
    string now;
    
// 获取当前时间
    now = Time_get();
    cout<<"编号及姓名:b11唐婧荣"<<endl;
    cout<<"b11_翻译_"<<now<<".txt"<<endl;

    // 数据转换
    cout<<"Please input a number less than 1,000,000,000: ";
    cin>>input;
    data_input(data, input);
    result =Transform(data);
    cout<<result<<endl;


    // 文件写入
    ofstream outfile((now + ".txt").c_str(),ios::out);

    if(outfile.is_open()){
        outfile<<"当前时间："<<now<<endl;
        outfile<<"输入的数字是："<<input<<endl;
        outfile<<"转换结果是："<<result<<endl;
        outfile.close();
    }
    else{
        cerr<<"无法打开文件！"<<endl;
    }
    
    ifstream infile((now + ".txt").c_str(),ios::in);
    if(infile.is_open()){
        cout << "文件内容：" << endl;
        string line;
        while (getline(infile, line)) {
            cout << line << endl;
        }
        infile.close();
    }
    else{
        cerr<<"无法打开文件！"<<endl;
    }
    return 0;
}