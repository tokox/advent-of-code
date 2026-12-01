#include <iostream>
#include <sstream>
#include <vector>
#include <string>
#include <algorithm>
using namespace std;

vector<int> readline()
{
	string s;
	if (!getline(cin, s))
		return {};
	stringstream ss(s);
	vector<int> v;
	int a;
	while (ss >> a)
	{
		v.push_back(a);
	}
	return v;
}

int main()
{
	int c = 0;
	vector<int> v = readline();
	while (!v.empty())
	{
		if (is_sorted(v.begin(), v.end()) || is_sorted(v.begin(), v.end(), greater<int>()))
		{
			bool ok = true;
			for (int i = 0; i < v.size() - 1; i++)
			{
				if (abs(v[i] - v[i + 1]) < 1 || abs(v[i] - v[i + 1]) > 3)
				{
					ok = false;
					break;
				}
			}
			if (ok)
				c++;
		}
		v = readline();
	}
	cout << c << endl;


	return 0;
}
