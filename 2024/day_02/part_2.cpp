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
		if (v.size() == 1)
			c++;
		else
		{
			for (int j = 0; j < (int) v.size(); j++)
			{
				if ((is_sorted(v.begin(), v.begin() + j, less<int>()) && is_sorted(v.begin() + j + 1, v.end(), less<int>()) && (j == 0 || j == v.size() - 1 || v[j - 1] < v[j + 1]))
					|| (is_sorted(v.begin(), v.begin() + j, greater<int>()) && is_sorted(v.begin() + j + 1, v.end(), greater<int>()) && (j == 0 || j == v.size() - 1 || v[j - 1] > v[j + 1])))
				{
					bool ok = true;
					for (int i = 0; i < (int) v.size() - 2; i++)
					{
						if (abs(v[i + (i >= j)] - v[i + 1 + (i + 1 >= j)]) < 1 || abs(v[i + (i >= j)] - v[i + 1 + (i + 1 >= j)]) > 3)
						{
							ok = false;
							break;
						}
					}
					if (ok)
					{
						c++;
						break;
					}
				}
			}
		}
		v = readline();
	}
	cout << c << endl;


	return 0;
}
